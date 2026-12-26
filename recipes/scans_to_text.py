"""One text file per scan, photo or PDF.  python recipes/scans_to_text.py data/files.csv texts/"""
import collections
import pathlib
import re
import sys

from common import column, run

folder = pathlib.Path(sys.argv[2])
folder.mkdir(parents=True, exist_ok=True)
files = collections.defaultdict(list)
for r in run("image-to-text", {"urls": column(sys.argv[1])}, max_usd=1.0):
    files[r["url"]].append(r)
for number, (url, pages) in enumerate(files.items(), 1):
    pages.sort(key=lambda r: r["page"])
    text = "\n\n".join(r["text"] for r in pages if r["status"] == "ok")
    problems = [f"page {r['page']}: {r['statusReason']}" for r in pages if r["status"] != "ok"]
    name = re.sub(r"[^A-Za-z0-9]+", "-", url.rsplit("/", 1)[-1])[:60]
    (folder / f"{number:03d}-{name}.txt").write_text(text, encoding="utf-8")
    print(f"{len(pages)} pages, {len(text)} characters: {url}", *problems, sep="\n  ")
