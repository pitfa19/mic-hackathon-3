"""One look for every paper figure and video frame. Import it, call use(), plot."""

# Roles, not decoration. The same role keeps the same colour in paper and video.
PALETTE = {
    "ink": "#1b1f24",       # text, axes
    "muted": "#6b7785",     # secondary text, grid labels
    "grid": "#e3e7ec",
    "paper": "#ffffff",     # figure background
    "baseline": "#91a4ba",  # starting method or organizer baseline
    "ours": "#3286f6",      # our method
    "highlight": "#e9a23b", # the one number the viewer must see
    "negative": "#d1495b",  # losses, failures, regressions
    "good": "#16af79",      # passes, wins
}
FONT = ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"]
VIDEO = {"width": 1920, "height": 1080, "fps": 30}
PAPER_WIDTH_IN = {"column": 3.4, "page": 7.0}


def use(medium="paper"):
    """Set matplotlib rcParams for 'paper' (vector, small type) or 'video' (1080p, large type)."""
    import matplotlib as mpl

    big = medium == "video"
    mpl.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": FONT,
        "font.size": 26 if big else 8,
        "axes.titlesize": 30 if big else 9,
        "axes.labelsize": 26 if big else 8,
        "axes.edgecolor": PALETTE["ink"],
        "axes.labelcolor": PALETTE["ink"],
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.color": PALETTE["grid"],
        "xtick.color": PALETTE["muted"],
        "ytick.color": PALETTE["muted"],
        "text.color": PALETTE["ink"],
        "figure.facecolor": PALETTE["paper"],
        "axes.facecolor": PALETTE["paper"],
        "axes.prop_cycle": mpl.cycler(color=[PALETTE[k] for k in ("ours", "baseline", "highlight", "good", "negative")]),
        "lines.linewidth": 4 if big else 1.2,
        "figure.dpi": 100 if big else 300,
        "savefig.dpi": 100 if big else 300,
        "savefig.bbox": "standard" if big else "tight",
        "pdf.fonttype": 42,
    })
    if big:
        mpl.rcParams["figure.figsize"] = (VIDEO["width"] / 100, VIDEO["height"] / 100)
