"""Challenge 3.12: GUI agent that sees only screenshots and acts with mouse and keyboard (no DOM, no API, no LLM at run time).

Eyes:  one YOLO detector (trained on layouts with other seeds) names every control by what it DOES ("act:magUp", "val:stage",
       "menu:open:focus"), whatever the vendor look calls it; a small OCR model reads labels and read-outs.
Hands: the window is maximised once; a missing panel is brought up with View > <panel> after Window > Close floating panels.
Loop:  every control step is act -> look -> compare the read-out with the goal -> correct.
"""
import difflib, json, math, os, re, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
MODEL = Path(os.environ.get("GUI312_MODEL", HERE / "model")); CONF = 0.25
LOG = []


def log(*a):
    LOG.append(" ".join(str(x) for x in a))
    if os.environ.get("GUI312_VERBOSE"): print("   .", LOG[-1], flush=True)


# ------------------------------------------------------------------------------------------------ eyes
class Detector:
    def __init__(self):
        import onnxruntime as ort
        self.meta = json.loads((MODEL / "meta.json").read_text()); self.names = self.meta["names"]
        o = json.loads((MODEL / "other.json").read_text()); self.kind = None; self.ban = {k: [self.names.index(n) for n in v] for k, v in o.items()}
        o = ort.SessionOptions(); o.intra_op_num_threads = int(os.environ.get("GUI312_THREADS", 4)); self.s = ort.InferenceSession(str(MODEL / "gui.onnx"), o, providers=["CPUExecutionProvider"]); self.inp = self.s.get_inputs()[0]

    def picture(self, im):
        """Box of a large noisy or textured picture (a camera image), from pixel noise alone; None when there is none."""
        g = im[:, :, :3].astype(np.float32).mean(2); T = 20; h, w = g.shape[0] // T * T, g.shape[1] // T * T
        r = np.abs(g[1:h, 1:w] - g[:h - 1, 1:w]); r = np.pad(r, ((1, 0), (1, 0)))[:h, :w].reshape(h // T, T, w // T, T)
        from scipy import ndimage as ndi
        m = ndi.binary_opening((r > 4).mean((1, 3)) > .5, np.ones((3, 3))); L, n = ndi.label(m)
        if not n: return None
        k = 1 + int(np.argmax(ndi.sum(m, L, range(1, n + 1)))); y, x = np.nonzero(L == k)
        return None if len(y) * T * T < 60000 else (int(x.min()) * T, int(y.min()) * T, int(x.max() + 1) * T, int(y.max() + 1) * T)

    def __call__(self, im, screen=None, conf=CONF):
        """Controls on the screen. A grey, noisy camera picture misleads the network about the panels beside it, so the picture is painted as a plain
        bright disc for a second pass; what that pass finds outside the picture counts first."""
        b = self.picture(im) if self.kind == "TEM" else None
        d = self.once(im, conf)
        if not b: return d
        x0, y0, x1, y1 = b; x = im.copy(); x[y0:y1, x0:x1] = (8, 8, 12); yy, xx = np.ogrid[y0:y1, x0:x1]; r = .36 * min(x1 - x0, y1 - y0)
        x[y0:y1, x0:x1][(xx - (x0 + x1) / 2) ** 2 + (yy - (y0 + y1) / 2) ** 2 < r * r] = (200, 200, 200)
        inside = lambda q: x0 - 5 < (q["box"][0] + q["box"][2]) / 2 < x1 + 5 and y0 - 5 < (q["box"][1] + q["box"][3]) / 2 < y1 + 5
        return [q for q in d if inside(q)] + [q for q in self.once(x, conf) if not inside(q)]

    def once(self, im, conf):
        h, w = im.shape[:2]; H, W = self.inp.shape[2:]; x = np.full((H, W, 3), 114, np.uint8); x[:h, :w] = im
        p = self.s.run(None, {self.inp.name: (x.transpose(2, 0, 1)[None] / 255).astype(np.float32)})[0][0].T
        if self.kind: p[:, [4 + i for i in self.ban[self.kind]]] = 0   # the instrument is given (info): names that only exist on the other one are ruled out
        c = p[:, 4:].argmax(1); s = p[np.arange(len(p)), 4 + c]; k = s > conf; p, c, s = p[k], c[k], s[k]
        b = np.stack([p[:, 0] - p[:, 2] / 2, p[:, 1] - p[:, 3] / 2, p[:, 0] + p[:, 2] / 2, p[:, 1] + p[:, 3] / 2], 1).clip(0, [w, h, w, h])
        out = []; o = np.argsort(-s); area = (b[:, 2] - b[:, 0]) * (b[:, 3] - b[:, 1])
        while len(o):
            i = o[0]; out.append(dict(cls=self.names[c[i]], conf=float(s[i]), box=[float(v) for v in b[i]]))
            ix = np.minimum(b[o, 2], b[i, 2]) - np.maximum(b[o, 0], b[i, 0]); iy = np.minimum(b[o, 3], b[i, 3]) - np.maximum(b[o, 1], b[i, 1])
            inter = ix.clip(0) * iy.clip(0); o = o[inter / (area[o] + area[i] - inter + 1e-9) < 0.6]
        return out


class Reader:
    def __init__(self):
        import logging; logging.disable(logging.INFO)
        from rapidocr import RapidOCR
        self.o = RapidOCR()

    def line(self, im, box, pad=1):
        """Text of one control (recognition only), several lines joined."""
        import cv2
        x0, y0, x1, y1 = [int(round(v)) for v in (box[0] - pad, box[1] - pad, box[2] + pad, box[3] + pad)]
        c = im[max(y0, 0):y1, max(x0, 0):x1]
        if c.size == 0: return ""
        f = max(1.0, 48 / max(c.shape[0], 1)) if c.shape[0] < 34 else 2.0; c = cv2.resize(c, None, fx=f, fy=f, interpolation=cv2.INTER_CUBIC)
        if c.shape[0] > 34 * 2 - 4 and (y1 - y0) > 34: return " ".join(t for t, _ in self.page(c))
        r = self.o(c, use_det=False, use_cls=False, use_rec=True); t = getattr(r, "txts", None)
        return (t[0] if t else "").strip()

    def page(self, im):
        r = self.o(im, use_det=True, use_cls=False, use_rec=True)
        return [] if r.txts is None else [(t, [float(np.min(b[:, 0])), float(np.min(b[:, 1])), float(np.max(b[:, 0])), float(np.max(b[:, 1]))]) for t, b in zip(r.txts, np.asarray(r.boxes))]


_D = _R = None
def eyes(kind=None):
    global _D, _R
    if _R is None: _R = Reader()
    if _D is None:
        if os.environ.get("GUI312_DEV"):                    # development only: control logic tested before the detector existed
            import dev_oracle; _D = dev_oracle.Oracle()
        else: _D = Detector()
    if hasattr(_D, "kind"): _D.kind = kind
    return _D, _R


# ------------------------------------------------------------------------------------------------ hands
VIEW = {"TEM": ["info", "gun", "beam", "mode", "mag", "focus", "illum", "ap", "align", "stage", "camera", "det", "scan", "eds"],
        "SEM": ["info", "vacuum", "gun", "beam", "align", "focus", "mag", "scan", "det", "stage", "auto"]}
GROUP = {"TEM": dict(magUp="mag", magDn="mag", mag="mag", fUp="focus", fDn="focus", fStd="focus", focus="focus", coarse="focus", fine="focus", brUp="illum", brDn="illum",
                     bright="illum", valve="beam", ht="gun", acq="camera", live="camera", stageGo="stage", x="stage", y="stage", stage="stage", stL="stage", stR="stage", stU="stage", stD="stage", stHome="stage"),
         "SEM": {"magUp": "mag", "magDn": "mag", "mag": "mag", "set:mag": "mag", "set:wd": "focus", "wd": "focus", "fUp": "focus", "fDn": "focus", "gvOpen": "gun", "gv": "gun", "kv": "gun", "acq": "scan",
                 "go": "stage", "sx": "stage", "sy": "stage", "stage": "stage", "auto:focus_only": "auto", "auto:focus": "auto", "auto:focus_coarse": "auto", "auto": "auto", "unfreeze": "scan"}}
RX = {"mag": r"\d[\d.,]*\s*[kM]?\s*[x×X]", "wd": r"\d\.\d+\s*mm", "kv": r"\d\s*kV", "ht": r"\d\s*kV", ("SEM", "stage"): r"\d+\.\d+.*\d+\.\d+", ("TEM", "stage"): r"\d.*m.*\d.*m", "focus": r"\d\s*.?m", "gv": r"(?i)open|clos"}
FALL = {("SEM", "kv"): [r"EHT\D{0,4}(\d+\.?\d*\s*kV)", r"(\d+\.\d+\s*kV)"], ("SEM", "mag"): [r"Mag\W{0,4}(\d[\d,]*\s*x)"], ("SEM", "wd"): [r"WD\D{0,4}(\d\.\d+\s*mm)"], ("SEM", "stage"): [r"Stage\D{0,4}(\d+\.\d+\s*,\s*\d+\.\d+)"],
        ("TEM", "mag"): [r"(\d[\d.,]*\s*k?\s*x)"], ("TEM", "ht"): [r"(\d{2,3}\s*kV)"]}
mid = lambda b: ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)


class UI:
    def __init__(self, screen, info):
        self.s, self.kind = screen, info["instrument"]; self.det, self.ocr = eyes(self.kind); self.d = []; self.im = None

    def look(self, wait=0.0):
        if wait: self.s.wait(wait)
        self.im = self.s.screenshot(); self.d = self.det(self.im, self.s); return self.d

    def get(self, name, conf=0.3):
        """Best detection of a control; a trailing ':on' marks the pressed state."""
        c = [d for d in self.d if (d["cls"] == name or d["cls"] == name + ":on") and d["conf"] >= conf]
        if not c and name[-2:] in ("Up", "Dn") and name.startswith("act:"): return self.partner(name)
        return max(c, key=lambda d: d["conf"] + 0.2 * (d["box"][0] > 2 and d["box"][2] < 1598 and d["box"][3] < 997)) if c else None

    def partner(self, name):
        """The other half of an up/down pair: exactly one button of the same size right beside the half that was recognised."""
        o = [d for d in self.d if d["cls"] == name[:-2] + {"Up": "Dn", "Dn": "Up"}[name[-2:]] and d["conf"] >= .5]
        if len(o) != 1: return None
        b = o[0]["box"]; w, h = b[2] - b[0], b[3] - b[1]; taken = lambda d: d["cls"].startswith(("act:", "val:", "in:")) and d["conf"] >= .5
        n = [d for d in self.d if d is not o[0] and not taken(d) and abs(d["box"][1] - b[1]) < 4 and abs(d["box"][3] - b[3]) < 4 and abs(d["box"][2] - d["box"][0] - w) < .3 * w
             and (0 <= d["box"][0] - b[2] < 14 or 0 <= b[0] - d["box"][2] < 14)]
        if len({round(d["box"][0] / 6) for d in n}) != 1: return None
        log("partner", name, "beside", o[0]["cls"]); return dict(max(n, key=lambda d: d["conf"]), cls=name)

    def click(self, d, wait=0.35): self.s.click(*mid(d["box"])); self.s.wait(wait)

    def top(self):
        """Rows of desktop above the window (0 when it is maximised): the first sharp change of colour going down, the same in most of five columns."""
        ys = []
        for x in (500, 650, 800, 950, 1100):
            c = self.im[:400, x - 2:x + 3].astype(float).mean(1)
            if np.abs(c[0] - [44, 62, 80]).max() > 14: ys.append(0); continue
            j = np.flatnonzero(np.abs(np.diff(c, axis=0)).max(1) > 25); ys.append(int(j[0]) + 1 if len(j) else 0)
        return int(np.median(ys))

    def ready(self):
        """Nothing in front (image viewer, open menu) and the window maximised: then menus, panels and bars are all on the screen."""
        self.look(); t = [d for d in self.d if d["cls"] == "type:title_bar" and d["box"][2] - d["box"][0] > 600]
        if not t: self.s.key("Escape"); self.look(.4); t = [d for d in self.d if d["cls"] == "type:title_bar" and d["box"][2] - d["box"][0] > 600]
        for k in range(4):                                     # decided by the desktop strip above the window, never by the title bar's box: a needless double-click would shrink a maximised window
            y = self.top()
            if y < 3: break
            b = t[0]["box"] if t and k == 0 and abs(t[0]["box"][1] - y) < 12 else None
            self.s.double_click(*((min(max(b[0], 0) + 90, 1500), (b[1] + b[3]) / 2) if b else ((800, 600, 1000)[k % 3], y + 14))); self.look(.8); log("maximised from", y)
        else: log("window not maximised")
        return self

    def menu(self, top, item):
        """Open a menu of the menu bar and choose an item, found by its meaning, then by its wording or place."""
        for t in range(3):
            tops = [d for d in self.d if d["cls"] == "type:menu_item" and d["box"][1] < 70]
            m = next((d for d in tops if self.ocr.line(self.im, d["box"]).strip().lower() == top.lower()), None)
            if m is None and tops: m = max(tops, key=lambda d: difflib.SequenceMatcher(None, self.ocr.line(self.im, d["box"]).lower(), top.lower()).ratio())
            if m is None: self.look(.4); continue
            self.click(m, .3); self.look(); it = self.get(item)
            if it is None:
                L = sorted([d for d in self.d if (d["cls"].startswith("menu:") or d["cls"] == "type:menu_item") and d["box"][1] > m["box"][3] + 2], key=lambda d: d["box"][1])
                if item.startswith("menu:open:") and L:
                    n = [g for g in VIEW[self.kind]]; L = L[-len(n):] if len(L) >= len(n) else L; i = n.index(item[10:]); it = L[i] if i < len(L) else None
                elif L: it = max(L, key=lambda d: difflib.SequenceMatcher(None, self.ocr.line(self.im, d["box"]).lower(), "close floating panels").ratio())
            if it is not None: self.click(it, .5); self.look(); return True
            self.s.key("Escape"); self.s.click(*mid(m["box"])); self.look(.3)
        log("menu failed", top, item); return False

    def need(self, *names, conf=0.35):
        """Make controls visible and reachable: names like 'act:magUp'. Returns their detections (None where not found)."""
        for t in range(4):
            r = [self.get(n, conf if t < 2 else .25) for n in names]
            if all(r): return r
            miss = next(n for n, q in zip(names, r) if not q); k = miss.split(":", 1)[1]; g = GROUP[self.kind].get(k)
            log("need", miss, "-> panel", g, "try", t)
            if os.environ.get("GUI312_SHOTS"):                 # debugging only: what the screen looked like
                from PIL import Image
                self.shot = getattr(self, "shot", 0) + 1; Image.fromarray(self.im).save("%s/%d_%02d_%s_%d.jpg" % (os.environ["GUI312_SHOTS"], int(time.time()), self.shot, k.replace(":", "-"), t), quality=75)
            if t == 0 or t == 2:
                self.menu("Window", "menu:closeAll")
                if g: self.menu("View", "menu:open:" + g)
                f = [d for d in self.d if d["cls"] == "type:title_bar" and 150 < d["box"][2] - d["box"][0] < 420 and d["box"][1] > 330]
                if f:                                          # a floating panel that opened low on the screen: up by its title bar
                    b = f[0]["box"]; self.s.drag(b[0] + 60, (b[1] + b[3]) / 2, b[0] + 60, 75); self.look(.3)
            else:                                              # a tall panel: scroll inside it (floating panel, else the docked column)
                f = [d for d in self.d if d["cls"] == "type:title_bar" and 150 < d["box"][2] - d["box"][0] < 420]
                for dy in (350, 350, 350, 350, -4000):
                    if f: x, y = (f[0]["box"][0] + f[0]["box"][2]) / 2, f[0]["box"][3] + 120
                    else: q = [d["box"] for d in self.d if d["cls"].startswith(("act:", "val:"))]; x, y = (150 if np.median([b[0] for b in q] or [0]) < 800 else 1450), 500
                    self.s.scroll(x, y, dy=dy); self.look(.3)
                    if all(self.get(n) for n in names): break
        return [self.get(n, .2) for n in names]

    def read(self, name, rx=None):
        """Text of a read-out: every copy on the screen is tried (one may be cut by a panel edge), then its panel, then the status line."""
        rx = RX.get((self.kind, name), RX.get(name, rx or r"\S"))
        for t in range(3):
            c = sorted([d for d in self.d if d["cls"] == "val:" + name and d["conf"] > .25], key=lambda d: -d["conf"])
            for d in c:
                for p in (0, 2, 5):
                    s = self.ocr.line(self.im, d["box"], p)
                    if re.search(rx, s): return s
            if c: log("read", name, "unclear", len(c))
            for f in FALL.get((self.kind, name), []):          # the same quantity on the page's status line or the picture's caption
                m = re.search(f, "  ".join(self.overlay()).replace("×", "x").replace("μ", "µ"))
                if m: log("read", name, "from the status line", m.group(1)); return m.group(1)
            if t == 0: self.need("val:" + name)
            else: self.look(.6)
        return ""

    def overlay(self): return [t for t, _ in self.ocr.page(self.im)]

    def fill(self, pairs, go):
        """Type values into fields and press their Set / Go button."""
        r = self.need(*["in:" + k for k, _ in pairs], "act:" + go)
        if not all(r): return False
        for d, (_, v) in zip(r, pairs):                        # click the left end: a button can cover the rest of the field
            b = d["box"]; self.s.click(b[0] + min(10, (b[2] - b[0]) / 2), (b[1] + b[3]) / 2)
            self.s.key("ControlOrMeta+a"); self.s.key("Delete"); self.s.type(v); self.s.wait(.1)
        self.click(r[-1], .8); self.look(); return True


def number(t, units):
    """First number in t with its unit; OCR spellings of micro are accepted. units: {suffix: factor}"""
    t = t.replace(",", "").replace("−", "-").replace("–", "-").replace("O", "0").replace("um", "µm").replace("μ", "µ").replace("pm", "µm").replace(" .", ".").replace("X", "x").replace("×", "x")
    m = re.search(r"(-?\s?\d+(?:\.\d+)?)\s*([a-zA-Zµ]*)", t)
    if not m: return None
    v, u = float(m.group(1).replace(" ", "")), m.group(2)
    return v * next((f for k, f in units.items() if k and u.lower().startswith(k.lower())), units.get("", 1))


# ------------------------------------------------------------------------------------------------ tasks
def parse_gui(screen, info):
    D, R = eyes(info["instrument"]); im = screen.screenshot(); meta = getattr(D, "meta", {"type": {}, "vocab": {}}); out = []
    for d in D(im, screen, .3):
        c = d["cls"].removesuffix(":on")
        if c.startswith("val:"): continue
        typ = c[5:] if c.startswith("type:") else meta["type"].get(c, "menu_item" if c.startswith("menu:") else "text_field" if c.startswith("in:") else "button")
        lab = "" if typ in ("image",) else R.line(im, d["box"]); V = meta["vocab"].get(c, {})
        if V:
            n = lambda t: re.sub(r"[^a-z0-9+%.]", "", t.lower()); q = max(V, key=lambda v: difflib.SequenceMatcher(None, n(v), n(lab)).ratio() + 1e-4 * V[v])
            if not n(lab): lab = max(V, key=V.get)
            elif difflib.SequenceMatcher(None, n(q), n(lab)).ratio() > .55 or not c.startswith("type:"): lab = q
        out.append(dict(bbox=d["box"], type=typ, label=lab))
    return out


def open_gun_valve(screen, info):
    u = UI(screen, info).ready()
    if u.kind == "SEM":
        for _ in range(3):
            d, = u.need("act:gvOpen")
            if d: u.click(d, 1.2); u.look()
            if "open" in u.read("gv").lower(): return
        return
    for _ in range(4):
        closed = any("valve" in t.lower() and "closed" in t.lower() and "col" in t.lower() for t in u.overlay()); d, = u.need("act:valve")
        if not closed and d and d["cls"].endswith(":on"): return
        if closed or (d and not d["cls"].endswith(":on")):
            if d: u.click(d, 2.2)
        u.look()
        if not any("valves closed" in t.lower() for t in u.overlay()): return


def acquire_image(screen, info):
    screen.key("Escape"); u = UI(screen, info).ready(); d, = u.need("act:acq"); before = screen.screenshot()
    if not d: return
    u.click(d, 8.0)
    for _ in range(10):                                        # the picture appears in the list (TEM: also in a viewer over the page)
        if np.mean(np.abs(screen.screenshot().astype(int) - before).max(-1) > 25) > .002: break
        screen.wait(2)
    screen.wait(1); screen.key("Escape"); screen.wait(.4)


def _mag(u):
    v = number(u.read("mag", r"\d"), {"": 1, "k": 1e3, "M": 1e6}); return v


def _tem_mag_to(u, target, tol=.02):
    last = None
    for _ in range(14):
        cur = _mag(u)
        if not cur: return
        e = math.log(target / cur)
        if abs(e) < tol: return
        n = max(1, int(round(abs(e) / math.log(1.27)))) if abs(e) > .1 else 1
        if last is not None and e * last < 0 and tol > .05: return
        if n == 1 and tol > .05 and abs(e) < .12: return
        b, = u.need("act:magUp" if e > 0 else "act:magDn")
        if not b: return
        for _ in range(n if n < 3 else n - 1): u.click(b, .25)
        last = e; u.look(.8)


def change_magnification(screen, info, factor):
    u = UI(screen, info).ready(); m = _mag(u); log("mag", m, "x", factor)
    if u.kind == "TEM": _tem_mag_to(u, m * factor, .1)
    else: _sem_set(u, "mag", "mag", m * factor, "%d", .05, {"": 1, "k": 1e3})


def _sem_set(u, field, val, target, fmt, tol, units):
    for _ in range(3):
        u.fill([(field, fmt % target)], "set:" + field); u.look(.8); v = number(u.read(val, r"\d"), units); log("set", field, target, "->", v)
        if v and abs(v / target - 1) < tol: return True
    return False


def _beam_nm(u):
    for t in u.overlay():
        m = re.search(r"([\d.]+)\s*(nm|.?m|mm)\s*beam", t.replace(" ", " "))
        if m: return float(m.group(1)) * (1 if m.group(2) == "nm" else 1e6 if m.group(2) == "mm" else 1e3)
    return None


def change_beam_diameter(screen, info, factor):
    u = UI(screen, info).ready(); b0 = _beam_nm(u); want = math.log(factor); done = 0; log("beam", b0, "x", factor)
    n = int(round(abs(want) / math.log(1.28))); name = "act:brUp" if want > 0 else "act:brDn"; b, = u.need(name)
    if not b: return
    for _ in range(n): u.click(b, .25)
    for _ in range(8):
        u.look(.6); b1 = _beam_nm(u)
        if not b0 or not b1: return
        e = want - math.log(b1 / b0); log("beam", b1, "left", round(e, 2))
        if abs(e) < .14: return
        b, = u.need("act:brUp" if e > 0 else "act:brDn")
        if b: u.click(b, .25)


def _view(u, full=False):
    """The live picture: the largest detected image; its middle part (no text overlays), or all of it with its place."""
    im = [d["box"] for d in u.d if d["cls"] == "type:image"]
    b = max(im, key=lambda b: (b[2] - b[0]) * (b[3] - b[1])) if im else [400, 150, 1300, 800]
    x0, y0, x1, y1 = [int(v) for v in b]; w, h = x1 - x0, y1 - y0
    if full: return u.im[y0:y1, x0:x1].astype(float).mean(-1), (x0, y0, w, h)
    s = int(min(w, h) * .30); cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    return u.im[cy - s:cy + s, cx - s:cx + s].astype(float).mean(-1)


def _blobs(v):
    """Bright compact features (SEM tin balls) in a grey picture: (x, y, radius) in px, largest first."""
    from scipy import ndimage as ndi
    g = ndi.gaussian_filter(v, 3); lo, hi = np.percentile(g, [20, 99.5]); m = ndi.binary_opening(g > (lo + hi) / 2, iterations=2); L, n = ndi.label(m)
    if not n or hi - lo < 12: return []
    a = ndi.sum(m, L, range(1, n + 1)); c = ndi.center_of_mass(m, L, range(1, n + 1)); return sorted([(x, y, math.sqrt(q / math.pi)) for (y, x), q in zip(c, a) if q > 30], key=lambda t: -t[2])


def find_feature(screen, info):
    """TEM: the picture has strong compact contrast, else step along a small spiral. SEM: choose a ball, centre it, zoom in on it."""
    from scipy import ndimage as ndi
    u = UI(screen, info).ready()
    if u.kind == "SEM":
        for _ in range(4):
            u.look(1.5); m = _mag(u); v, (bx, by, bw, bh) = _view(u, full=True); B = _blobs(v); log("SEM balls", len(B), "mag", m)
            if m >= 18000 and B: return
            if not B or not m: return
            fld = number(u.read("field", r"\d"), {"nm": 1e-3, "µ": 1, "mm": 1e3, "": 1}) or 1.0034e6 / m; px = fld / bw
            x, y, r = min([q for q in B if q[2] > .35 * B[0][2]], key=lambda q: math.hypot(q[0] - bw / 2, q[1] - bh / 2)); X, Y = _stage_um(u)
            before = v; dx, dy = (x - bw / 2) * px, (y - bh / 2) * px; log("ball", round(x), round(y), round(r), "px; move um", round(dx, 2), round(dy, 2))
            if math.hypot(x - bw / 2, y - bh / 2) > .06 * bw:   # centre it; the sign of the stage axes is checked on the picture
                for sg in ((1, -1), (-1, 1), (1, 1), (-1, -1)):
                    u.fill([("sx", "%.3f" % ((X + sg[0] * dx) / 1e3)), ("sy", "%.3f" % ((Y + sg[1] * dy) / 1e3))], "go"); u.look(2.5); w, _ = _view(u, full=True); c = _blobs(w)
                    if c and min(math.hypot(q[0] - bw / 2, q[1] - bh / 2) for q in c if q[2] > .6 * r or q is c[0]) < .08 * bw: log("centred, axes", sg); break
            _sem_set(u, "mag", "mag", min(max(m * 4, 20000), 30000), "%d", .05, {"": 1, "k": 1e3})
        return
    for k in range(9):
        u.look(1.0); v = ndi.gaussian_filter(_view(u), 2); c = (np.percentile(v, 99.5) - np.percentile(v, .5)) / (v.mean() + 5); log("feature contrast", round(c, 2))
        if c > .25 or k == 8: return
        a = u.need("act:" + ("stR" if k % 4 == 0 else "stU" if k % 4 == 1 else "stL" if k % 4 == 2 else "stD"))[0]
        if not a: return
        for _ in range(1 + k // 2): u.click(a, .5)


def _focus_nm(u): return number(u.read("focus", r"\d"), {"nm": 1, "µ": 1e3, "u": 1e3, "mm": 1e6, "": 1})


def _tem_focus_to(u, target, tol=60):
    """Defocus read-out to a target (nm): coarse then fine steps, the step learned from the read-out."""
    step = {}; mode = None; miss = 0
    for _ in range(40):
        cur = _focus_nm(u)
        if cur is None: return False
        e = target - cur
        if abs(e) < tol: return True
        for m in (("coarse", "fine") if abs(e) > step.get("coarse", 0) * .7 else ("fine",)):
            if m in step and abs(e) < .5 * step[m]: continue
            break
        if m != mode:
            b, = u.need("act:" + m)
            if b: u.click(b, .3); u.look(); mode = m
            else:
                miss += 1; u.ready()
                if miss > 2: return False
                continue
        n = int(np.clip(round(abs(e) / step[m]), 1, 25)) if m in step else 1; b, = u.need("act:fUp" if e > 0 else "act:fDn")
        if not b: return False
        for _ in range(n): u.click(b, .12)
        u.look(.5); new = _focus_nm(u)
        if new is not None and new != cur: step[m] = abs(new - cur) / n; log("focus", cur, "->", new, "target", round(target), m, round(step[m], 1))
        elif m in step: return abs(e) < 2 * step[m]
    return False


def _sharp(v, s=1.5):
    """Edge energy of the smoothed picture minus what the pixel noise alone gives (two halves of the pixels, cross product)."""
    from scipy import ndimage as ndi
    v = v / (v.mean() + 1e-6); a, b = v[::2][:v.shape[0] // 2], v[1::2][:v.shape[0] // 2]; f = lambda q, ax: ndi.gaussian_filter(q, s, order=(1 - ax, ax)); return float(sum(np.mean(f(a, k) * f(b, k)) for k in (0, 1)))


def _sem_wd(u, wd): return _sem_set(u, "wd", "wd", wd, "%.4f", .0008, {"": 1})


def _peak(w, v, guess):
    """Top of a smooth peak (parabola through the logarithm, strong points count more): one noisy point cannot decide it."""
    b = .95 * min(v.min(), 7e-4); k = v > b + .35 * (v.max() - b)
    if k.sum() < 4: return guess
    c = w[k].mean(); p = np.polyfit(w[k] - c, np.log(v[k] - b), 2, w=v[k] - b); x = c - p[1] / 2 / p[0] if p[0] < 0 else guess
    return float(np.clip(x, w.min() - .012, w.max() + .012))


def maximize_focus(screen, info):
    u = UI(screen, info).ready()
    if u.kind == "SEM":
        # at low magnification the depth of field hides the defocus: zoom in, search the working distance for the sharpest picture, zoom back
        m0 = _mag(u); wd = number(u.read("wd", r"\d"), {"": 1}); m1 = min(max(40000, m0), 60000)
        if m1 > 1.1 * m0: _sem_set(u, "mag", "mag", m1, "%d", .05, {"": 1, "k": 1e3})
        def scan(W):
            S = []
            for w in W:
                _sem_wd(u, w); q = []
                for _ in range(3): u.look(1.0); q.append(_sharp(_view(u)))
                S.append(float(np.median(q)))
            log("WD scan", [round(w, 4) for w in W], [round(v * 1e4, 2) for v in S]); return np.array(S)
        S = scan(wd + np.linspace(-.1, .1, 11))
        for m in (20000, 10000):                               # every setting equally sharp: nothing in view, so zoom out to bring something in
            if S.max() > 1.4 * np.median(S) or m1 <= m: break
            m1 = m; log("flat scan: zoom out to", m); _sem_set(u, "mag", "mag", m1, "%d", .05, {"": 1, "k": 1e3}); S = scan(wd + np.linspace(-.1, .1, 11))
        wd = (wd + np.linspace(-.1, .1, 11))[int(S.argmax())]; W = wd + np.linspace(-.018, .018, 7); S = scan(W); c = _peak(W, S, W[int(S.argmax())])
        W2 = c + np.linspace(-.006, .006, 5); S2 = scan(W2); wd = _peak(np.r_[W, W2], np.r_[S, S2], c); log("WD peak", round(c, 4), "->", round(wd, 4))
        _sem_wd(u, wd)
        if abs(m1 / m0 - 1) > .1: _sem_set(u, "mag", "mag", m0, "%d", .05, {"": 1, "k": 1e3})
        return
    b, = u.need("act:fStd")                                    # standard (eucentric) lens setting, then the picture decides
    if b: u.click(b, 1.0); u.look()
    log("standard focus read-out", _focus_nm(u))


def store_image(screen, info, folder):
    from PIL import Image
    u = UI(screen, info).ready(); kv = number(u.read("ht" if u.kind == "TEM" else "kv", r"\d"), {"": 1}); x, y = _stage_um(u)
    p = Path(folder) / ("image_HT%gkV_X%.3fum_Y%.3fum.png" % (kv, x, y)); p.parent.mkdir(parents=True, exist_ok=True); u.look(); Image.fromarray(u.im).save(p); return str(p)


def _stage_um(u):
    for _ in range(3):
        t = u.read("stage", r"\d").replace(",", " , ").replace("−", "-").replace("–", "-"); log("stage", repr(t))
        n = re.findall(r"-?\s?\d+(?:\s?\.\s?\d+)?", t); f = lambda s: float(s.replace(" ", ""))
        if u.kind == "SEM":
            if len(n) >= 2: return f(n[0]) * 1e3, f(n[1]) * 1e3
        else:
            m = re.findall(r"(-?\s?\d+(?:\.\d+)?)\s*([nµuμpm]+m)", t)
            if len(m) >= 2: return tuple(f(v) * (1e-3 if k.startswith("n") else 1e3 if k == "mm" else 1) for v, k in m[:2])
        u.look(.6)
    raise RuntimeError("stage read-out not readable")


def _tem_stage_to(u, x, y):
    for _ in range(3):
        if not u.fill([("x", "%.3f" % x), ("y", "%.3f" % y)], "stageGo"): break
        u.look(1.5); a, b = _stage_um(u); log("stage", a, b, "asked", x, y)
        if abs(a - x) < .1 and abs(b - y) < .1: return
    J = {}                                                     # a look without X / Y fields: arrows, whose directions are measured (the stage axes are turned and may be reversed)
    for k in ("stR", "stU"):
        p = np.array(_stage_um(u)); q, = u.need("act:" + k)
        if not q: return
        u.click(q, .4); u.look(.4); J[k] = np.array(_stage_um(u)) - p
    M = np.column_stack([J["stR"], J["stU"]]); log("arrow steps um", M.round(4).tolist())
    for _ in range(6):
        d = np.array([x, y]) - _stage_um(u)
        if np.abs(d).max() < .08 or abs(np.linalg.det(M)) < 1e-9: return
        n = np.linalg.solve(M, d)
        for k, o, v in (("stR", "stL", n[0]), ("stU", "stD", n[1])):
            q, = u.need("act:" + (k if v > 0 else o))
            for _ in range(min(int(round(abs(v))), 150) if q else 0): u.click(q, .06)
        u.look(.6)


def run_api_sequence(screen, info, calls):
    u = UI(screen, info).ready()
    for c in calls:
        log("call", c)
        try:
            if "column_valves.open" in c or "CHAMBER_VALVE" in c: open_gun_valve(screen, info)
            elif "magnification.value" in c: _tem_mag_to(u, float(c.split("=")[1]), .02)
            elif "AP_MAG" in c: _sem_set(u, "mag", "mag", float(re.findall(r'"([\d.]+)"', c)[0]), "%d", .03, {"": 1, "k": 1e3})
            elif "defocus +=" in c: f = _focus_nm(u); _tem_focus_to(u, f + float(c.split("+=")[1]) * 1e9)
            elif "AP_WD" in c: _sem_set(u, "wd", "wd", float(c.split(",")[1].strip(" )")) * 1e3, "%.4f", .0008, {"": 1})
            elif "relative_move" in c: d = [float(v) * 1e6 for v in re.findall(r"=(-?[\d.]+(?:e-?\d+)?)", c)]; x, y = _stage_um(u); _tem_stage_to(u, x + d[0], y + d[1])
            elif "MoveStage" in c:
                x, y = [float(v) * 1e3 for v in re.findall(r"-?\d+\.?\d*(?:e-?\d+)?", c.split("(", 1)[1])[:2]]
                for _ in range(3):
                    u.fill([("sx", "%.4f" % x), ("sy", "%.4f" % y)], "go"); u.look(2.0); a, b = _stage_um(u)
                    if abs(a / 1e3 - x) < .0015 and abs(b / 1e3 - y) < .0015: break
            elif "acquire_camera_image" in c or "Grab" in c: acquire_image(screen, info)
        except Exception as ex: log("call failed", repr(ex))
        u = UI(screen, info).ready()
    screen.wait(1.5)
