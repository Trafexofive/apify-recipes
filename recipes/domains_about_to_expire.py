"""Which of my (or my clients') domains expire soon?  python recipes/domains_about_to_expire.py data/domains.csv 60 out.csv"""
import sys

from common import column, run, save

days = int(sys.argv[2])
rows = run("domain-whois-checker", {"domains": column(sys.argv[1])}, max_usd=1.0)
# Some registries (.de, .eu, .nl ...) publish no expiry date: keep those rows visible instead of dropping them.
due = [r for r in rows if r.get("daysToExpiry") is None or r["daysToExpiry"] <= days]
due.sort(key=lambda r: (r.get("daysToExpiry") is None, r.get("daysToExpiry") or 0))
save(sys.argv[3], due, ["domain", "status", "daysToExpiry", "expiryDate", "registrar", "statusReason"])
