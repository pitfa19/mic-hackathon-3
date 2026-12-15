"""3.2 side probe: does the public standalone SEM simulator page (no key) run headless, and are its controls in the DOM?"""
import pathlib
from playwright.sync_api import sync_playwright
OUT = pathlib.Path(__file__).resolve().parent.parent / "out"
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True, args=["--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    page = b.new_page(viewport={"width": 1440, "height": 900})
    errs = []
    page.on("pageerror", lambda e: errs.append(str(e)[:150]))
    page.goto("https://virtual-sem-hackathon.bracara-photonics.com/", wait_until="load", timeout=60000)
    page.wait_for_timeout(5000)
    print(page.evaluate("""() => ({title: document.title, elements: document.querySelectorAll('*').length,
      inputs: document.querySelectorAll('input').length, buttons: document.querySelectorAll('button').length,
      selects: document.querySelectorAll('select').length, canvases: [...document.querySelectorAll('canvas')].map(c => [c.id, c.width, c.height]),
      buttonText: [...document.querySelectorAll('button')].map(b => b.textContent.trim()).filter(Boolean).slice(0, 40),
      specimenOptions: [...document.querySelectorAll('select')].map(s => [s.id, [...s.options].map(o => o.value).slice(0, 12)]).slice(0, 8)})"""))
    page.screenshot(path=str(OUT / "sem_standalone.png"))
    print("pageerrors:", errs[:3])
    b.close()
