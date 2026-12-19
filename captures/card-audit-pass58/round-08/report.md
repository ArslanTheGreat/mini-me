# Pass 58 round 08

- Test: `scripts/test/test_card_pass58_round08.py`
- Fault/Fix: Draw page clamps the scroll to the new content ends. After rebuilding Prism or Rough content, drawPageNow calls clampCollectionScroll so Prism is top and Rough bottom stays inside the canvas.
- TEST ONLY, 0 Studio Play frames.
