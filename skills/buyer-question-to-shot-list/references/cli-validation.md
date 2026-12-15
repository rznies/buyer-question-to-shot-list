# CLI validation

Use for a saved brief, a reproducible example, or a requested validation run. The Python CLI validates reviewed evidence. It does not collect evidence from a product URL.

1. Work from the root of the [project checkout](https://github.com/rznies/buyer-question-to-shot-list). Use the [Calendly intake](https://github.com/rznies/buyer-question-to-shot-list/blob/main/examples/calendly-booking.json) as the schema. Match `product.id` to each `evidence[].product_id`; link evidence and proposals by `topic`. Use anonymous `speaker_key` values and stable `source_id` values. Keep the recorded retrieval method.
2. With Python 3.10 or later, run:

   ```sh
   python shotlist.py examples/calendly-booking.json
   python shotlist.py examples/calendly-booking.json --json
   ```

   Substitute the reviewed intake path for a new product. The checked output must show `ready for shot planning` with a shot on passing topics, and `needs more evidence` with no shot on failures. The checker catches duplicate source IDs, people, canonical URLs, and repeated excerpts; it cannot tell whether the evidence really supports a proposed shot.
3. If Python or the checkout is unavailable, return the brief directly and say it was not CLI-validated.
