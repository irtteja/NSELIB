"""Fetch raw research inputs for one Nifty 500 company.

Usage: python3 -I fetch_company.py SYMBOL BSECODE OUTDIR

Writes into OUTDIR/SYMBOL/:
  screener.txt   - Screener.in page text: quarterly results, 10Y P&L, balance sheet,
                   cash flow, ratios, shareholding (consolidated, falls back to standalone)
  filings.txt    - BSE announcements list, 1 Aug-30 Nov 2026 (subject, category, date, PDF URL)
  transcript.txt - text of the latest earnings-call transcript PDF (if filed)
  presentation.txt - latest investor presentation text (if filed)
"""
import sys, re, json, time, subprocess, html
from pathlib import Path
from datetime import datetime
import requests

sym, code, out = sys.argv[1], sys.argv[2], Path(sys.argv[3])
d = out / sym
d.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36"}

def screener():
    for suffix in ("consolidated/", ""):
        r = requests.get(f"https://www.screener.in/company/{sym}/{suffix}", headers=UA, timeout=30)
        if r.status_code == 200 and "Quarterly Results" in r.text:
            t = r.text
            t = re.sub(r"(?s)<script.*?</script>|<style.*?</style>", " ", t)
            t = re.sub(r"</(tr|p|h\d|li|div)>", "\n", t)
            t = re.sub(r"<t[dh][^>]*>", " | ", t)
            t = html.unescape(re.sub(r"<[^>]+>", " ", t))
            t = "\n".join(re.sub(r"[ \t]+", " ", l).strip() for l in t.splitlines())
            t = re.sub(r"\n{2,}", "\n", t)
            i = t.find("About")
            return f"[source: https://www.screener.in/company/{sym}/{suffix}]\n" + t[i if i > 0 else 0:][:60000]
        time.sleep(1)
    return "screener: not found"

(d / "screener.txt").write_text(screener())

def pdftext(url, name):
    try:
        r = requests.get(url, headers={**UA, "Referer": "https://www.bseindia.com/"}, timeout=60)
        if r.status_code != 200 or not r.content.startswith(b"%PDF"):
            return False
        p = d / (name + ".pdf"); p.write_bytes(r.content)
        subprocess.run(["pdftotext", "-layout", str(p), str(d / (name + ".txt"))], timeout=120)
        p.unlink()
        return True
    except Exception:
        return False

from bse import BSE
rows = []
with BSE(download_folder=str(d)) as b:
    for page in range(1, 6):
        try:
            r = b.announcements(page_no=page, scripcode=str(code),
                                from_date=datetime(2026, 8, 1), to_date=datetime(2026, 11, 30))
        except Exception as e:
            break
        t = r.get("Table", [])
        rows += t
        if len(t) < 50:
            break
lines, tr, pres = [], None, None
for x in rows:
    att = x.get("ATTACHMENTNAME") or ""
    url = f"https://www.bseindia.com/xml-data/corpfiling/AttachLive/{att}" if att else ""
    subj = (x.get("NEWSSUB") or "").strip()
    cat = (x.get("SUBCATNAME") or x.get("CATEGORYNAME") or "").strip()
    lines.append(f"{(x.get('NEWS_DT') or '')[:10]} | {cat} | {subj[:220]} | {url}")
    low = (subj + " " + cat).lower()
    if not tr and att and ("transcript" in low):
        tr = url
    if not pres and att and ("investor presentation" in low or "analyst" in low and "presentation" in low):
        pres = url
(d / "filings.txt").write_text("\n".join(lines) or "no filings found")
got_tr = pdftext(tr, "transcript") if tr else False
got_pr = pdftext(pres, "presentation") if pres else False
print(json.dumps({"symbol": sym, "filings": len(rows), "transcript": bool(got_tr), "presentation": bool(got_pr),
                  "screener_chars": (d / "screener.txt").stat().st_size}))
