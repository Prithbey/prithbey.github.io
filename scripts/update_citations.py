"""Fetch the total citation count from the Google Scholar profile and write citations.json.
If Scholar blocks the request or the page format changes, the previous value is kept."""
import json, re, sys, datetime, urllib.request

PROFILE = "https://scholar.google.com/citations?user=ehEWbc4AAAAJ&hl=en"
OUT = "citations.json"

try:
    old = json.load(open(OUT))
except Exception:
    old = {}

try:
    req = urllib.request.Request(PROFILE, headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
        "Accept-Language": "en-US,en;q=0.9"})
    html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
    cells = re.findall(r'class="gsc_rsb_std">(\d+)<', html)  # [cites all, cites recent, h all, h recent, i10 all, i10 recent]
    if len(cells) < 3:
        raise ValueError("citation table not found (Scholar may have blocked the request)")
    new = {"citations": int(cells[0]), "h_index": int(cells[2]),
           "updated": datetime.date.today().isoformat()}
    if new["citations"] < old.get("citations", 0) * 0.5:
        raise ValueError("implausible drop in citations; keeping previous value")
    json.dump(new, open(OUT, "w"))
    print("updated:", new)
except Exception as e:
    print("kept previous value:", old, "| reason:", e)
    sys.exit(0)
