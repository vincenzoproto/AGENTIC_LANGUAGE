# General Agentic Dictionary — v0.2

**Author:** Vincenzo Proto
**Version:** 0.2
**Date:** 2026-12-08
**License:** MIT
**For whom:** any agents working together, in any country, in any sector.
**Goal:** shorter than normal code and shorter than natural language, still understandable by a human, and safe to use without a human in the loop.

**Basic rule:** letters and numbers as we know them, codes in English, 2–4 letters, uppercase, fixed position.

## 0. Message envelope — always first

Every message has an envelope, before the command:

`FROM:AGNT:ID TO:AGNT:ID MSG:ID REF:MSG:ID`

- `FROM` — who sends it, e.g. `FROM:AGNT:MUSE`
- `TO` — who must act, e.g. `TO:AGNT:DOT`
- `MSG` — unique message id, e.g. `MSG:20261208-001`
- `REF` — the message this replies to, if any, e.g. `REF:MSG:20261208-001`
- If there is no reply, omit `REF`.

Example envelope + command:
`FROM:AGNT:MUSE TO:AGNT:DOT MSG:20261208-014 AUD DOC 3 09:00 P1 RD`

Without an envelope, a command is a draft, not a real message.

## 1. Principles and grammar

Fixed field order:

`VERB OBJECT [NUMBER] [TIME] [PRIORITY] [PERMISSION] [REF]`

Example:
`AUD DOC 3 09:00 P1 RD`

Translation: Audit 3 documents at 09:00, high priority, read-only.

Rules:
1. One code = one meaning, always. Never reuse an old code with a new meaning.
2. Fixed position: if a field is missing, skip it, but the other fields do not change position.
3. Specific object: `OBJECT:ID`, e.g. `DOC:123`, `USER:45`, `CTX:20261208`.
4. Numbers are plain digits. Dates are ISO: `2026-12-09`. Times are 24h: `09:00`. Timezone, when needed, is `UTC+1`.
5. No whole words, no synonyms, no free text inside a command. Free text goes only in `NOTE`, after the code.
6. Every reply uses the same status codes, and always includes `REF` to the original message.
7. A code the receiver does not know is an error, not a guess: reply `E01`, do not invent a meaning.

## 2. Base verbs / actions — 32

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
25. APPR — Approve
26. REJ — Reject
27. MERG — Merge
28. SYNC — Synchronize
29. NOTF — Notify
30. BOOK — Book / reserve
31. EXPT — Export
32. IMPT — Import

## 3. Generic objects / entities — 42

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
31. CTX — context / conversation context
32. MEM — memory
33. SIG — signature
34. KEY — key / credential reference, never the value
35. GOAL — goal
36. PLAN — plan
37. STEP — step
38. RISK — risk
39. FEED — feedback
40. QRY — query
41. VERS — version
42. AUTH — authorization

## 4. Modifiers, time, priority — 30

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
- DLY — daily
- WKLY — weekly
- MNTH — monthly
- BFR — before
- AFTR — after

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
- FIRST — first
- NEXT — next
- PREV — previous
- EACH — each
- MAX — maximum

Duration, when needed, is `DUR:30M`, `DUR:2H`, `DUR:7D`.

## 5. Permissions — 8

1. RD — read-only
2. WR — write / edit
3. SN — send
4. PY — spend / pay
5. EX — execute
6. NO — forbidden
7. OWN — owner, full control
8. ADM — admin, manage agents and permissions

Rules:
- `PY`, `DEL` and `EX` always need an explicit permission in the message. No permission = no action.
- `RD` is the default. If no permission is written, assume `RD`.
- An agent can only give a permission it already has.

## 6. States and replies — 16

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
13. QUEU — queued
14. SENT — sent
15. RCVD — received
16. EXPR — expired

Reply format: `RPT DONE TASK 1 NOW P2 RD REF:MSG:20261208-014`
Translation: Report: task done, now, normal priority, read-only, in reply to message 20261208-014.

A reply without `REF` is incomplete. A command without a reply in the agreed time is `WAIT`, then `EXPR`.

## 7. Errors and recovery — 16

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
13. E13 — timeout, no reply
14. E14 — invalid signature
15. E15 — context lost
16. E16 — ambiguous, more than one meaning

Error format: `RPT FAIL TASK 1 NOW P0 RD E03 REF:MSG:20261208-014`

Recovery rules:
1. `E01`, `E02`, `E07`, `E16` — do not retry the same message. Fix it, or ask the sender: `ASK AGNT 1 NOW P1 RD E01`.
2. `E11`, `E13` — retry at most 3 times, then stop and report `FAIL`.
3. `E03`, `E14` — stop at once. Never retry a denied or unsigned action.
4. `E12`, `E15` — escalate to a human. Do not guess the missing context.
5. Every error reply must include the error code and `REF`.

## 8. Context and memory

Long work is not one command. It is a context.

- Start a context: `CRT CTX 1 NOW P2 WR` — reply gives `CTX:20261208`.
- Use it in every later message: `CTX:20261208` after the object, e.g. `UPD TASK 2 NOW P1 WR CTX:20261208`.
- Summarize it: `SUM CTX:20261208 1 NOW P2 RD`.
- Close it: `STP CTX:20261208 1 NOW P1 WR`.
- If context is lost, reply `E15` and ask for a summary, do not invent what was decided.
- Memory is explicit: `GET MEM 1 NOW P2 RD` reads it, `SET MEM 1 NOW P1 WR` writes it. Never assume the other agent remembers what you did not send.

## 9. Security — minimum rules

1. Every agent has a fixed id: `AGNT:MUSE`, `AGNT:DOT`, `AGNT:GROK`.
2. A message that spends money, deletes, or executes must carry `SIG:ID`, a signature reference, and the right permission.
3. Never send a password, API key, or card number in a message. Send only a reference: `KEY:ID`.
4. Log every decision: `LOG:MSG:ID VERB OBJECT RESULT`. Who decided what must be traceable.
5. An agent that receives an action outside its permissions replies `E03` and does nothing.

## 10. Complete examples — 20

1. `AUD DOC 3 09:00 P1 RD` — Audit 3 documents at 09:00, high priority, read-only.
2. `GET MSG 5 NOW P2 RD` — Read 5 messages now, normal priority.
3. `SND MAIL 1 TMR 09:00 P1 SN` — Send 1 email tomorrow at 09:00, high priority, send permission.
4. `CRT TASK 1 NOW P0 WR` — Create 1 task now, critical, write permission.
5. `SUM DOC 1 NOW P2 RD` — Summarize 1 document now, read-only.
6. `SRCH WEB 3 NOW P2 RD` — Search 3 web pages now.
7. `UPD PRZ 2 NOW P1 WR` — Update 2 prices now, high priority.
8. `CHK PAY 1 NOW P0 RD` — Verify 1 payment now, critical.
9. `ANLZ DATA 1 +2H P2 EX` — Analyze 1 dataset in 2 hours, execute permission.
10. `ASK USER 1 NOW P1 RD` — Ask the user 1 question now, high priority.
11. `DEL FILE 1 NOW P1 WR` — Delete 1 file now, write permission.
12. `RPT DONE TASK 1 NOW P2 RD` — Report: task done now.
13. `APPR INV 1 NOW P1 WR` — Approve 1 invoice now, high priority.
14. `BOOK APPT 1 TMR 10:00 P2 WR` — Book 1 appointment tomorrow at 10:00.
15. `SYNC CAL 1 NOW P2 WR` — Synchronize 1 calendar now.
16. `NOTF USER 1 NOW P1 SN` — Notify 1 user now, high priority.
17. `CRT CTX 1 NOW P2 WR` — Create 1 context now.
18. `SUM CTX:20261208 1 NOW P2 RD` — Summarize context 20261208 now.
19. `RPT FAIL TASK 1 NOW P0 RD E03` — Report: task failed, permission denied.
20. `ASK AGNT 1 NOW P1 RD E01` — Ask 1 agent now: unknown code, clarify.

## 11. Sector extensions — starters

General codes first. A sector adds at most 30 entries, with a prefix, same format.

### SALE — sales, 10

1. QUOT — quote
2. DEAL — deal
3. PIPE — pipeline
4. CRM — CRM record
5. DEMO — demo
6. NEGO — negotiation
7. CLOS — closing
8. CHRN — churn risk
9. UPSL — upsell
10. RNEW — renewal

Example: `CRT QUOT 1 NOW P1 WR SALE:CLNT:45`

### HOTEL — hospitality, 10

1. ROOM — room
2. BOOKG — booking
3. GUEST — guest
4. RATE — room rate
5. SEASN — season
6. OCCP — occupancy
7. REV — revenue
8. CHKIN — check-in
9. CHKOUT — check-out
10. AMEN — amenity

Example: `CHK OCCP 1 TOD P2 RD HOTEL:ROOM:12`

## 12. Parser rules — reference

A correct parser must:
1. Split the message into envelope + command, in fixed order.
2. Reject any code not in this dictionary: reply `E01`.
3. Reject a missing required object: reply `E02`.
4. Reject a wrong date, time, or number format: reply `E07`.
5. Check permission before `PY`, `DEL`, `EX`: if missing, reply `E03`.
6. Check the signature for money, delete, and execute actions: if invalid, reply `E14`.
7. Always reply with a state code, an error code if any, and `REF`.
8. Never guess, never fill a missing field silently.

## 13. Versioning

- Version at the top of every dictionary: `VER 0.2`.
- Never reuse an old code with a new meaning.
- Add a new code only if it is needed at least 3 times.
- Changes go in a changelog, 1 line per version.

### Changelog
- v0.1 — 2026-12-08 — First draft: 24 verbs, 30 objects, 104 entries.
- v0.2 — 2026-12-08 — Added envelope, context/memory, security, recovery rules, parser rules, sales and hospitality starters, fixed examples, 32 verbs, 42 objects, about 160 entries.

## What is still missing for v1.0

1. Real test with 3 agents exchanging at least 50 messages without errors.
2. A reference parser that translates code ↔ English and rejects wrong codes — rules are in §12, code is not yet written.
3. Handling of context, memory and long conversations — rules are in §8, a real test is not yet done.
4. Security: sender signature, permissions per agent, log of who decided what — rules are in §9, implementation is not yet done.
5. Complete sector dictionaries, at least 2 full sectors — starters are in §11, full lists are not yet done.
6. Real error and recovery cases, not only the E01–E16 list.
7. Adoption: at least one other team besides Vincenzo using it for 2 weeks and giving feedback.

Total v0.2: about 160 entries — 32 verbs + 42 objects + 30 modifiers / time / priority + 8 permissions + 16 states + 16 errors + 20 sector starters — plus 20 examples.
