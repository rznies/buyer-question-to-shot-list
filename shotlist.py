"""Turn a reviewed evidence file into a traceable shooting brief."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit


def canonical(url):
    parts = urlsplit(url)
    if parts.scheme != "https" or not parts.hostname or parts.username or parts.password:
        raise ValueError("Expected a public HTTPS source link.")
    path = parts.path.rstrip("/")
    reddit = re.match(r"(/r/[^/]+/comments/[a-z0-9]+)", path, re.I)
    if reddit and parts.hostname.lower() in ("reddit.com", "www.reddit.com", "old.reddit.com"):
        return "https://www.reddit.com" + reddit[1].lower()
    return urlunsplit(("https", parts.netloc.lower(), path or "/", "", ""))


def compile_brief(pack):
    product = pack["product"]
    canonical(product["url"])
    rows = []
    for proposal in pack["proposals"]:
        distinct = []
        source_ids, speakers, urls, excerpts = set(), set(), set(), set()
        for ev in pack["evidence"]:
            if ev["product_id"] != product["id"] or ev["topic"] != proposal["topic"]:
                continue
            url = canonical(ev["url"])
            quote = " ".join(ev["excerpt"].split()).casefold()
            if not quote or not ev["speaker_key"] or not ev["source_id"]:
                continue
            if (ev["source_id"] in source_ids or ev["speaker_key"] in speakers
                    or url in urls or quote in excerpts):
                continue
            distinct.append(ev)
            source_ids.add(ev["source_id"])
            speakers.add(ev["speaker_key"])
            urls.add(url)
            excerpts.add(quote)
        confirmed = len(distinct) >= 2
        rows.append(dict(proposal, evidence=distinct, status="ready for shot planning" if confirmed
                         else "needs more evidence", shot=proposal["shot"] if confirmed else None))
    return {"product": product, "questions": rows}


def markdown(result):
    p = result["product"]
    lines = [f'# Shot brief: {p["name"]}', "", f'[Official product page]({p["url"]})',
             "", p["brief"], "", "Evidence-backed plan. No physical fit has been tested.", ""]
    for q in result["questions"]:
        lines += [f'## {q["question"]}', "", f'**{q["status"].capitalize()}** · {len(q["evidence"])} independent source(s)', ""]
        for ev in q["evidence"]:
            lines += [f'- [{ev["source_id"]}]({ev["url"]}): “{ev["excerpt"]}”']
        lines += ["", f'**Shot:** {q["shot"] or "Not proposed until the evidence bar is met."}', ""]
        if q["shot"]:
            lines += ["**Before filming:**", *[f"- {v}" for v in q["verify"]], "", q["do_not_claim"], ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("evidence_file", type=Path, help="Reviewed evidence and proposed shots in JSON.")
    parser.add_argument("--json", action="store_true", help="Output the checked brief as JSON.")
    args = parser.parse_args()
    try:
        result = compile_brief(json.loads(args.evidence_file.read_text(encoding="utf-8")))
        print(json.dumps(result, indent=2, ensure_ascii=False) if args.json else markdown(result))
    except (ValueError, KeyError, TypeError, OSError) as err:
        parser.exit(2, f"Invalid input: {err}\n")


if __name__ == "__main__":
    main()
