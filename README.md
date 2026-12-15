# Buyer Question to Shot List

**Can an AeroPress Go pack inside a different insulated mug?** Two owners asked that independently. This prototype turns their questions into one shot the crew can film.

[Open the generated shot brief](examples/aeropress-go-shot-brief.md) · [Inspect the evidence file](examples/aeropress-go.json) · [Read the reusable Firecrawl skill](skills/buyer-question-to-shot-list/SKILL.md)

## Run the proof

Python 3.10+. No packages, API key or network connection needed for the saved example.

```sh
python shotlist.py examples/aeropress-go.json
python shotlist.py examples/aeropress-go.json --json
python -m unittest -v
```

## What ran live

Firecrawl Search found the two threads. Firecrawl Scrape verified the brand's included-mug packing claim. Normal scraping could not retrieve the Reddit threads, so Alexandria's ScrapeCreators Reddit provider retrieved both original posts. The evidence file keeps just the relevant public excerpts and links, not full threads or usernames.

## What this version does

The CLI turns a **reviewed** evidence file into a Markdown or JSON brief. It checks the exact product ID, rejects duplicate threads, evidence and speakers, and withholds the shot below two independent sources. The skill documents the research and editorial pass for a new product. This prototype does not automate judgment, accept any URL in the CLI, or prove third-party fit. The shot is a filming plan, not filmed footage.

For another product, run the workflow in the skill with a Firecrawl-connected agent, review its evidence and shot proposals, then run the same CLI on the new file.
