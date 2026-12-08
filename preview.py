import sys, base64, pathlib
from playwright.sync_api import sync_playwright
times = [float(x) for x in sys.argv[1:]]
here = pathlib.Path(__file__).parent
out = here / "prev"; out.mkdir(exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1920, "height": 1080})
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto((here / "index.html").as_uri())
    pg.evaluate("window.ready")
    print("TOTAL", pg.evaluate("window.TOTAL"), errs)
    for t in times:
        d = pg.evaluate(f"window.frame({t})")
        (out / f"t{t:05.2f}.jpg").write_bytes(base64.b64decode(d.split(",")[1]))
    print(errs)
    b.close()
