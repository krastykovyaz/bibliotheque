#!/usr/bin/env python3
"""art/*.svg -> art/png/*.png the same way as the pipeline's assets stage (covers 3000x3000, pictures 1600x900), with headless Chrome.
Each picture is tried a few times: Chrome can fail or hang when several books are rendered at once."""
import glob, os, shutil, subprocess, tempfile, time
os.makedirs("art/png", exist_ok=True)
for svg in sorted(glob.glob("art/*.svg")):
    name = os.path.splitext(os.path.basename(svg))[0]
    png = f"art/png/{name}.png"
    if os.path.exists(png) and os.path.getmtime(png) >= os.path.getmtime(svg):
        continue
    w, h = (3000, 3000) if name.startswith("cover") else (1600, 900)
    wrap = os.path.abspath("art/png/_wrap.html")
    open(wrap, "w").write(f'<style>html,body{{margin:0}}img{{display:block;width:{w}px;height:{h}px}}</style><img src="file://{os.path.abspath(svg)}">')
    for attempt in range(6):
        profile = tempfile.mkdtemp()
        try:
            subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                            f"--user-data-dir={profile}", "--virtual-time-budget=8000", f"--screenshot={os.path.abspath(png)}", f"--window-size={w},{h}", f"file://{wrap}"],
                           check=True, capture_output=True, timeout=90)
            break
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
            if os.path.exists(png) and os.path.getmtime(png) >= os.path.getmtime(svg):
                break
            print("retry", name, flush=True)
            time.sleep(5)
        finally:
            shutil.rmtree(profile, ignore_errors=True)
    else:
        raise SystemExit("could not render " + name)
    os.remove(wrap)
print(len(glob.glob("art/png/*.png")), "png")
