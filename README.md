# Apify recipes: CSV in, CSV out

Five small Python scripts for jobs that come up with lists of websites, domains and files. Each one reads the first column of
a CSV, runs an [Apify](https://apify.com) actor and writes the result to a file. Every script was run before it was committed.

| Job | Script | Actor it uses | Price of the actor |
|---|---|---|---|
| Get an email, phone and LinkedIn page for each company website | [`emails_from_websites.py`](recipes/emails_from_websites.py) | [Contact Extractor](https://apify.com/cleverlord/website-contact-extractor) | $2.50 per 1,000 sites with a contact |
| Find out who on a list uses Shopify, HubSpot, WordPress ... | [`who_uses_this_tool.py`](recipes/who_uses_this_tool.py) | [Website Tech Stack Detector](https://apify.com/cleverlord/website-tech-stack-detector) | $2.00 per 1,000 sites analysed |
| See which domains expire soon | [`domains_about_to_expire.py`](recipes/domains_about_to_expire.py) | [Domain Checker](https://apify.com/cleverlord/domain-whois-checker) | $1.00 per 1,000 domains |
| Save full-page screenshots without cookie banners | [`save_screenshots.py`](recipes/save_screenshots.py) | [Website Screenshot](https://apify.com/cleverlord/website-screenshot) | $3.00 per 1,000 pictures |
| Turn scans, receipt photos and PDFs into text files | [`scans_to_text.py`](recipes/scans_to_text.py) | [Image to Text OCR](https://apify.com/cleverlord/image-to-text) | $3.00 per 1,000 pages |

**Disclosure:** I wrote these actors, and I earn money when people use them. Dead sites, blocked pages and broken files are
free. A missing web page (404) costs $0.001 with the screenshot actor, a blank or unreadable page $0.001 with the OCR actor. The scripts are free to use and change.

## Set up

```bash
git clone https://github.com/Trafexofive/apify-recipes && cd apify-recipes
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
export APIFY_TOKEN=...   # Apify Console > Settings > API & Integrations
```

A free Apify account is enough to try them.

## Run

```bash
.venv/bin/python recipes/emails_from_websites.py data/websites.csv out.csv
.venv/bin/python recipes/who_uses_this_tool.py data/websites.csv WordPress out.csv
.venv/bin/python recipes/domains_about_to_expire.py data/domains.csv 60 out.csv
.venv/bin/python recipes/save_screenshots.py data/pages.csv shots/
.venv/bin/python recipes/scans_to_text.py data/files.csv texts/
```

Each run stops by itself at $1 of charges. The limit is `max_usd` in the script.

## Good to know

- **An empty result has a reason.** Look at `status` and `statusReason` before you decide that a company has no email.
- **"unknown" is not "no".** `who_uses_this_tool.py` says `unknown` when a site could not be read.
- **Some registries publish no expiry date**, .de and .nl for example. Those domains stay in the list with an empty date.
- **Emails are personal data** in many countries. Check the page in `foundOn`, and the rules that apply to you, before writing to anyone.
- The contact extractor takes up to 600 websites per run. Split longer lists.

`data/receipt.jpg` is a smaller copy of [ReceiptSwiss.jpg](https://commons.wikimedia.org/wiki/File:ReceiptSwiss.jpg) by Audrius Meskauskas (Audriusa), [CC BY-SA 3.0](http://creativecommons.org/licenses/by-sa/3.0/).
The MIT licence covers the scripts, not that picture.
