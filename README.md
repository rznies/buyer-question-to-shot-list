# Buyer Question to Shot List

**Can an AeroPress Go pack inside a different insulated mug?** Two owners asked that independently. This prototype turns their questions into one shot the crew can film.

[Open the generated shot brief](examples/aeropress-go-shot-brief.md) · [Inspect the evidence file](examples/aeropress-go.json) · [Read the reusable Firecrawl skill](skills/buyer-question-to-shot-list/SKILL.md)

## Featured demo: Calendly

Two Calendly hosts reported that invitees were seeing the wrong time zone. Firecrawl Search found the discussions; Scrape verified both reports and Calendly's official default behavior. The film shows the same slot in New Delhi and Dubai and highlights the selector to check.

[Watch the 20-second walkthrough](demos/calendly/Afterstill-Calendly-Proof.mp4) · [Read the shot brief and sources](examples/calendly-booking-shot-brief.md) · [View the reviewed evidence](examples/calendly-booking.json) · [View HyperFrames source](demos/calendly/index.html)

The booking cards illustrate the documented behavior. They are not a screen recording or a completed booking. The AeroPress example below shows the separate Alexandria fallback.

```sh
python shotlist.py examples/calendly-booking.json
```

## Sample output

### Shot brief: AeroPress Go

[Official product page](https://aeropress.com/products/aeropress-go-travel-coffee-press)

A short travel coffee press. AeroPress confirms it packs into its own included mug; third-party fit is not verified.

Evidence-backed plan. No physical fit has been tested.

#### Can I pack the AeroPress Go inside a different insulated mug?

**Ready for shot planning** · 2 independent source(s)

- [reddit:hzubc1](https://www.reddit.com/r/AeroPress/comments/hzubc1/any_better_cups_eg_insulated_sealable_andor/): “Any better cups (e.g. insulated, sealable, and/or cupholder-friendly) that the Aeropress Go can fit into?”
- [reddit:1fr7z3o](https://www.reddit.com/r/AeroPress/comments/1fr7z3o/insulated_mug_for_aeropress_go/): “I want an insulated stainless mug that it will fit into… I ordered one on Amazon but the bottom dimension was too small.”

**Shot:** Lock the overhead camera. Nest the dry press in the included mug as a control, then repeat with one identified insulated mug. Cut to a side close-up and close the lid in frame. If the lid will not close, show the gap.

**Before filming:**
- Record the exact replacement mug model and size.
- Measure its narrowest inner width and usable depth with the lid closed.
- Use the same packed press in both takes. Confirm lid closure on the real pair before labeling either result.

Do not imply a third-party mug fits, that it is approved, or that this test proves brewing stability.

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
