"""CSV in, actor run, CSV out. Needs APIFY_TOKEN in the environment (Apify Console > Settings > API & Integrations)."""
import csv
import os
import sys

from apify_client import ApifyClient


def column(path: str) -> list[str]:
    """First column of a CSV or a plain text file, without a header if there is one."""
    with open(path, newline="", encoding="utf-8-sig") as f:
        values = [row[0].strip() for row in csv.reader(f) if row and row[0].strip()]
    return values[1:] if values and values[0].lower() in {"url", "urls", "domain", "domains", "website", "name", "file"} else values


def run(actor: str, run_input: dict, max_usd: float) -> list[dict]:
    """Start the actor, wait, return its rows. The run stops by itself when it has charged max_usd."""
    token = os.environ.get("APIFY_TOKEN") or sys.exit("Set APIFY_TOKEN first.")
    client = ApifyClient(token)
    result = client.actor(f"cleverlord/{actor}").call(run_input=run_input, max_total_charge_usd=max_usd, logger=None)
    if result is None or result.status != "SUCCEEDED":
        sys.exit(f"Run ended as {result.status if result else 'unknown'}.")
    return list(client.dataset(result.default_dataset_id).iterate_items())


def save(path: str, rows: list[dict], fields: list[str]) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} rows in {path}")
