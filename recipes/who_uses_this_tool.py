"""Which companies on my list use Shopify (or HubSpot, WordPress ...)?  python recipes/who_uses_this_tool.py data/websites.csv WordPress out.csv"""
import sys

from common import column, run, save

wanted = sys.argv[2].lower()
rows = []
for r in run("website-tech-stack-detector", {"urls": column(sys.argv[1])}, max_usd=1.0):
    found = [t for t in r.get("technologies") or [] if wanted in t["name"].lower()]
    proof = found[0]["evidence"][0]["match"] if found and found[0].get("evidence") else ""
    # "no" only where the site could be read; a blocked site is not a "no"
    r["uses"] = "yes" if found else "no" if r["status"] == "ok" else "unknown"
    rows.append({**r, "proof": proof})
save(sys.argv[3], sorted(rows, key=lambda r: r["uses"], reverse=True), ["domain", "uses", "proof", "status", "statusReason"])
