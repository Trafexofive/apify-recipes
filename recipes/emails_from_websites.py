"""Emails and phone numbers for a list of company websites.  python recipes/emails_from_websites.py data/websites.csv out.csv"""
import sys

from common import column, run, save

rows = run("website-contact-extractor", {"domains": column(sys.argv[1])}, max_usd=1.0)
for r in rows:
    r["phone"] = next((p["value"] if isinstance(p, dict) else p for p in r.get("phones") or []), "")
    r["linkedin"] = (r.get("socials") or {}).get("linkedin", "")
    # where the address was found, so you can check it before you write to anyone
    r["foundOn"] = next((e["sourcePage"] for e in r.get("emails") or [] if e["value"] == r.get("primaryEmail")), "")
save(sys.argv[2], rows, ["domain", "status", "statusReason", "primaryEmail", "foundOn", "phone", "linkedin"])
