"""Show the call the organiser's client makes; with no API key it must fail."""
import importlib.util, sys, time
spec = importlib.util.spec_from_file_location("afm_client", sys.argv[1])
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
twin = m.Twin("https://smartafm.com")  # no key
for name, fn in [("schema() -> GET /api/me", twin.schema),
                 ("image(mode='AC Mode', points=64, hold=True) -> POST /api/runs",
                  lambda: twin.image(mode="AC Mode", points=64, hold=True))]:
    t = time.time()
    try:
        print(name, "OK", fn())
    except Exception as e:
        print(f"{name} FAILED after {time.time()-t:.2f}s: {type(e).__name__}: {e}")
