import sys, base64, pathlib, subprocess, os
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).parent.resolve()
scenes = [int(x) for x in sys.argv[3:]]
FPS = 30
(here / sys.argv[2]).mkdir(exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto((here / sys.argv[1]).as_uri())
    pg.evaluate("window.ready")
    starts = pg.evaluate("window.STARTS"); total = pg.evaluate("window.TOTAL")
    ends = starts[1:] + [total]
    for i in scenes:
        f0, f1 = round(starts[i] * FPS), round(ends[i] * FPS)
        tmp = here / sys.argv[2] / f"tmp_{i:02d}.mp4"; dst = here / sys.argv[2] / f"s{i:02d}.mp4"
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                               "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), str(tmp)],
                              stdin=subprocess.PIPE)
        for n in range(f0, f1):
            d = pg.evaluate(f"window.frame({n / FPS})")
            ff.stdin.write(base64.b64decode(d.split(",")[1]))
        ff.stdin.close()
        if ff.wait() == 0:
            os.replace(tmp, dst); print("ok", i, flush=True)
    b.close()
