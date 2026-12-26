"""Full-page pictures of a list of pages, without cookie banners.  python recipes/save_screenshots.py data/pages.csv shots/"""
import pathlib
import re
import sys
import urllib.request

from common import column, run

folder = pathlib.Path(sys.argv[2])
folder.mkdir(parents=True, exist_ok=True)
for r in run("website-screenshot", {"urls": column(sys.argv[1])}, max_usd=1.0):
    if r["status"] != "ok":
        print("skipped", r["url"], r["statusReason"])
        continue
    target = folder / (re.sub(r"[^a-z0-9]+", "-", r["url"].split("://")[-1].lower()).strip("-")[:80] + pathlib.PurePath(r["imageUrl"].split("?")[0]).suffix)
    urllib.request.urlretrieve(r["imageUrl"], target)
    print("saved", target)
