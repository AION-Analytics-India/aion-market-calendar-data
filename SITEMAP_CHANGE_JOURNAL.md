# Sitemap change journal

2026-11-16: The Lithuanian publisher now validates effective MIC overrides and the reviewed 2026 closure table. No new external feed, network request, or Indian data writer.

2026-12-10: LICENSE file added (MIT, same text as the calendar packages). No data, code, feed or consumer change.

2026-12-26: Added in/holidays_2027.json and rebuilt in/manifest.json (years 2026 and 2027, dataset 2026.12.26.1). Data file only: no code, feed, schema or consumer change. in/holidays_2026.json is unchanged (hash ec568988...).

2026-12-26 (later): in/holidays_2027.json reconciled against every 2027 circular (dataset 2026.12.26.2). No date or session changed; BSE equity events, Muhurat announcement events, weekend_holidays and source_register added. No new code, feed or consumer.

2026-12-26 (2026 correction, owner-authorised exception to the 2026 freeze): in/holidays_2026.json gains MCX_SPECIAL_20260115 (MCX morning closed, evening open, MCX/TRD/017/2026); the 16 MCX holiday records cite MCX/TRD/636/2025 (commit bd90eb2, source text only). Dataset 2026.12.26.4. No other event, file or consumer change.

2026-12-26 (CR_20261226_06): in/holidays_2027.json, NSE_COMMODITY_HOLIDAY_20270101 loses the 08:45-08:59 segment copied from MCX (NSE/COM/78146: morning session 09:00-17:00); dataset 2026.12.26.5. 2026 unchanged (1 Jan 2026 is past; the 2026 freeze exception covered only MCX 15 Jan). No code or consumer change.

2026-12-26 (lt 2027): lt/holidays_2027.json rebuilt from Nasdaq Baltic's published 2027 trading holidays per venue; new review record ingest/sources/nasdaq_baltic_2027.json; ingest/venue_validation.py checks 2027 against it like 2026 (REVIEWS table); tests extended. lt dataset 2026.12.26.1. No new feed or consumer.
