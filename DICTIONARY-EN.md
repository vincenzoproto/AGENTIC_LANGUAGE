# General Agentic Dictionary — Draft v0.1

**For whom:** agents working together. **Goal:** shorter than normal code and shorter than natural language, still understandable by a human.
**Basic rule:** letters and numbers as we know them, codes in English, 2–4 letters, uppercase, fixed position.

## 1. Principles and grammar

Fixed field order:

`VERB OBJECT [NUMBER] [TIME] [PRIORITY] [PERMISSION]`

Example:
`AUD DOC 3 09:00 P1 RD`

Translation: Audit 3 documents at 09:00, high priority, read-only.

Rules:
1. One code = one meaning, always.
2. Fixed position: if a field is missing, skip it, but the other fields do not change position.
3. Specific object: `OBJECT:ID`, e.g. `DOC:123`, `USER:45`.
4. No whole words, no synonyms.
5. Every reply uses the same status codes.

## 2. Base verbs / actions — 24

1. AUD — Audit / check
2. CHK — Verify
3. GET — Get / read
4. SET — Set
5. UPD — Update an existing item
6. CRT — Create
7. DEL — Delete
8. SND — Send
9. RPT — Report
10. SUM — Summarize
11. SRCH — Search
12. LST — List
13. ANLZ — Analyze
14. CMP — Compare
15. SCH — Schedule / plan
16. RUN — Run / execute
17. STP — Stop
18. ASK — Ask
19. ANS — Answer
20. TRK — Track
21. MOV — Move
22. CPY — Copy
23. TRN — Translate
24. PRC — Process

## 3. Generic objects / entities — 30

1. DOC — document
2. MSG — message
3. FILE — file
4. TASK — task
5. USER — user
6. CLNT — client
7. ORD — order
8. PRD — product
9. PRZ — price
10. DATA — data
11. REPT — report
12. MAIL — email
13. CAL — calendar
14. APPT — appointment
15. PAY — payment
16. INV — invoice
17. IMG — image
18. VID — video
19. LINK — link
20. NOTE — note
21. CHAT — chat
22. AGNT — agent
23. SYS — system
24. DB — database
25. WEB — website / web page
26. EVNT — event
27. LEAD — lead / contact
28. TKT — ticket
29. LOG — log
30. SRVC — service

## 4. Modifiers, time, priority — 20

Time:
- NOW — now
- TOD — today
- TMR — tomorrow
- ASAP — as soon as possible
- +1H — in 1 hour
- +2H — in 2 hours
- +24H — in 24 hours
- 09:00 — exact time
- 2026-12-09 — exact date
- W1 — within 1 week

Priority:
- P0 — critical
- P1 — high
- P2 — normal
- P3 — low

Modifiers:
- ALL — all
- NEW — new
- OLD — old
- TOP — first / top
- LAST — last
- ONLY — only

## 5. Permissions — 6

1. RD — read-only
2. WR — write / edit
3. SN — send
4. PY — spend / pay
5. EX — execute
6. NO — forbidden

## 6. States and replies — 12

1. OK — received
2. DONE — done
3. WAIT — waiting
4. TODO — to do
5. PROG — in progress
6. FAIL — failed
7. HOLD — on hold
8. CNCL — cancelled
9. PART — partial
10. NEED — input needed
11. CONF — confirmed
12. RJCT — rejected

Reply format: `RPT DONE TASK 1 NOW P2 RD` = Report: task done, now, normal priority, read-only.

## 7. Errors — 12

1. E01 — unknown code
2. E02 — missing object
3. E03 — permission denied
4. E04 — time expired
5. E05 — missing data
6. E06 — duplicate
7. E07 — wrong format
8. E08 — agent not found
9. E09 — limit exceeded
10. E10 — conflict
11. E11 — retry
12. E12 — human needed

Error format: `RPT FAIL TASK 1 NOW P0 RD E03`

## 8. Complete examples — 12

1. `AUD DOC 3 09:00 P1 RD` — Audit 3 documents at 09:00, high priority, read-only.
2. `GET MSG 5 NOW P2 RD` — Read 5 messages now, normal priority.
3. `SND MAIL 1 TMR 09:00 P1 SN` — Send 1 email tomorrow at 09:00, high priority, send permission.
4. `CRT TASK 1 NOW P0 WR` — Create 1 task now, critical, write permission.
5. `SUM DOC 1 NOW P2 RD` — Summarize 1 document now, read-only.
6. `SRCH WEB 3 NOW P2 RD` — Search 3 web pages now.
7. `UPD PRZ 2 NOW P1 WR` — Update 2 prices now, high priority.
8. `CHK PAY 1 NOW P0 RD` — Verify 1 payment now, critical.
9. `RUN ANLZ DATA 1 +2H P2 EX` — Run analysis on 1 dataset in 2 hours, execute permission.
10. `ASK USER 1 NOW P1 RD` — Ask the user 1 question now, high priority.
11. `DEL FILE 1 NOW P1 WR` — Delete 1 file now, write permission.
12. `RPT DONE TASK 1 NOW P2 RD` — Report: task done now.

## 9. Versioning and sector extension

- Version at the top of every dictionary: `VER 0.1`.
- Never reuse an old code with a new meaning.
- Add a new code only if it is needed at least 3 times.
- Sector extension with a prefix: e.g. `HOTEL:`, `SALE:`, then the general code. Example: `AUD HOTEL:VA 3 09:00 P1 RD`.
- Each sector adds at most 30 entries, in the same format.
- Changes go in a changelog, 1 line per version.

## What is missing for v1.0

1. Real test with 3 agents exchanging at least 50 messages without errors.
2. A reference parser that translates code ↔ English and rejects wrong codes.
3. Handling of context, memory and long conversations, not only single commands.
4. Security: sender signature, permissions per agent, log of who decided what.
5. Complete sector dictionaries, at least 2 sectors, e.g. sales and hospitality.
6. Real error and recovery cases, not only the E01–E12 list.
7. Adoption: at least one other team besides Vincenzo using it for 2 weeks and giving feedback.

Total draft v0.1: about 104 entries — 24 verbs + 30 objects + 20 modifiers / time / priority + 6 permissions + 12 states + 12 errors — plus 12 examples.
