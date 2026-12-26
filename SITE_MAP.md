# Shared market calendar data

Official Nasdaq Baltic 2026 review -> ingest/sources/nasdaq_baltic_2026.json -> ingest/venue_validation.py -> ingest/__main__.py verify/publish -> lt/holidays_2026.json and lt/manifest.json -> installed client cache. A present MIC overrides only its own mapping. in/ and lt/holidays_2027.json are unchanged. ingest/manifest.py enforces file hashes and completeness. schemas/ documents the public data shapes. tests/test_venue_review.py and .github/workflows/selfcheck.yml verify this boundary.

CI uses ingest/schema_gate.py with the checked-in JSON Schemas. The Indian sources schema accepts the already published name-to-string mapping as well as historical string lists. No Indian payload, consumer, or release change.

LICENSE: MIT, the same text as the calendar packages, added 10 December 2026. It covers the data and code in this repository, which the README already described as MIT licensed.

Indian 2027 data, added 26 December 2026: in/holidays_2027.json (exchange holidays for every Indian segment, from the NSE and MCX notices of 22 December 2026 and the NSE holiday master) beside in/holidays_2026.json, both listed in in/manifest.json. Written as Indian event objects by a one-off build from the saved exchange sources, then sealed with python -m ingest publish --no-push --package in. Same consumers and the same refresh path; no new feed, code or dependency.

Indian 2027 data reconciled, 26 December 2026: every 2027 event cites its own exchange circular, read directly; in/holidays_2027.json gains weekend_holidays (reference only) and source_register keys, which the package does not read. README gains a Yearly checks section (holiday lists, the 1 February Budget session, Muhurat timings).
