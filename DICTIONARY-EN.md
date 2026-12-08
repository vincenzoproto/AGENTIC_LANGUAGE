# General Agentic Dictionary — v1.0

**Author:** Vincenzo Proto
**Version:** 1.0
**Date:** 2026-12-08
**License:** MIT
**For whom:** any agent, in any country, in any sector. No human language is required to use it, only this dictionary.
**Goal:** a complete, compact, universal language for agents working together — shorter than natural language, shorter than normal code, still understandable by a human, and safe to use without a human in the loop.

**Basic rule:** letters and numbers as we know them. Codes are English, 2–4 letters, uppercase. One code = one meaning, always. Never reuse a code with a new meaning.

## 0. Message envelope — always first

Every real message has an envelope, before the command. A command without an envelope is a draft, not a message.

Format:

`FROM:AGNT:<sender> TO:AGNT:<receiver> MSG:<id> [REF:MSG:<id>] [SIG:<id>] [CTX:<id>]`

- `FROM` — who sends it, e.g. `FROM:AGNT:MUSE`
- `TO` — who must act, e.g. `TO:AGNT:DOT`
- `MSG` — unique message id, e.g. `MSG:20261208-001`. Use date + sequence: `YYYYMMDD-NNN`.
- `REF` — the message this replies to, if any, e.g. `REF:MSG:20261208-001`. Omit it for a new message.
- `SIG` — signature reference, required for money, delete and execute actions (see §9). Omit it otherwise.
- `CTX` — conversation context id, e.g. `CTX:20261208`. Omit it for a one-off message.

Example:

`FROM:AGNT:MUSE TO:AGNT:DOT MSG:20261208-014 AUD DOC 3 09:00 P1 RD`

Translation: Muse asks Dot to audit 3 documents at 09:00, high priority, read-only.

## 1. Principles and grammar

### 1.1 Command grammar

`VERB OBJECT [NUMBER] [TIME] [PRIORITY] [PERMISSION] [CTX:<id>] [ERR]`

- `VERB` — one verb from §2, required.
- `OBJECT` — one object from §3, or a sector object from §12, required.
- `NUMBER` — plain digits, e.g. `3`. Required only when the command counts things.
- `TIME` — one time code from §4, or an exact time `09:00`, or an exact date `2026-12-09`, or a relative time `+2H`.
- `PRIORITY` — `P0`, `P1`, `P2` or `P3`. Default is `P2` if omitted.
- `PERMISSION` — one permission from §5. Default is `RD` (read-only) if omitted.
- `CTX:<id>` — trailing context tag, e.g. `CTX:20261208`. Use it when the command belongs to a longer conversation (see §8).
- `ERR` — an error code from §7, e.g. `E03`. Only in replies that report a failure.

### 1.2 Specific objects

`OBJECT:ID`, e.g. `DOC:123`, `USER:45`, `CTX:20261208`, `TASK:7`.

Sector objects use a sector prefix: `SALE:QUOT`, `HOTEL:ROOM`, `EDUC:CRS`. The part after the colon is the object code.

### 1.3 Reply grammar

A reply is a normal message with `REF` in the envelope, and usually verb `RPT`:

`RPT <STATE> OBJECT [NUMBER] [TIME] [PRIORITY] [PERMISSION] [ERR]`

The state comes right after `RPT`. Example: `RPT DONE TASK 1 NOW P2 RD` — Report: task done now.

### 1.4 Rules (fixed in v1.0)

1. One code = one meaning, always. Never reuse an old code with a new meaning.
2. Fixed position: if a field is missing, skip it, but the other fields do not change position.
3. Numbers are plain digits. Dates are ISO: `2026-12-09`. Times are 24h: `09:00`. A timezone, when needed, is written `UTC+1` after the time.
4. Durations are written `DUR:30M`, `DUR:2H`, `DUR:7D`.
5. No whole words, no synonyms, no free text inside a command. Free text goes only in a `NOTE` object, after the code, and only when a human must read it.
6. Every reply uses the same state codes (§6), always includes `REF` to the original message, and includes an error code (§7) when it reports a failure.
7. A code the receiver does not know is an error, not a guess: reply `E01`. Never invent a meaning.
8. A reply without `REF` is incomplete. A command without a reply in the agreed time is `WAIT`, then `EXPR`.

### 1.5 Fixes from v0.2

- `REF` is an envelope field, not a command field. v0.2 listed it in both places; v1.0 keeps it in the envelope only.
- `TOP` and `FIRST` had the same meaning in v0.2. In v1.0 `TOP` means highest ranked, `FIRST` means first in order.
- `RUN ANLZ DATA` (two verbs) was an invalid example in early drafts. In v1.0 a command has exactly one verb: `ANLZ DATA` or `RUN DATA`, never both.
- `REST` as a verb (restore) and as a restaurant object collided. In v1.0 the verb stays `REST` (restore) and the hospitality object is `DINE` (dining).
- `PART` as a state (partial) and as a partner object collided. In v1.0 the state stays `PART` and the sales object is `PTNR` (partner).

## 2. Verbs / actions — 48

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
33. SUBM — Submit
34. REVW — Review
35. ARCH — Archive
36. REST — Restore
37. BACK — Back up
38. SPLT — Split
39. FLTR — Filter
40. SORT — Sort
41. TAG — Tag / label
42. GRNT — Grant
43. RVOK — Revoke
44. ASSN — Assign
45. ESCL — Escalate
46. REMD — Remind
47. PRIO — Prioritize
48. CANC — Cancel

## 3. Generic objects / entities — 60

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
43. ADDR — address
44. PHON — phone number
45. LANG — language
46. CURR — currency
47. AMNT — amount
48. DATE — date
49. TIME — time
50. LOC — location
51. TEAM — team
52. ROLE — role
53. POLC — policy
54. RULE — rule
55. HIST — history
56. STAT — statistic
57. SCORE — score
58. DEAD — deadline
59. BUDG — budget
60. SRC — source

## 4. Modifiers, time, priority — 40

Time — 20 (18 named codes + 2 formats: an exact time `09:00` and an exact date `2026-12-09`):
- NOW — now
- TOD — today
- TMR — tomorrow
- YDA — yesterday
- ASAP — as soon as possible
- +1H — in 1 hour
- +2H — in 2 hours
- +24H — in 24 hours
- 09:00 — exact time (24h)
- 2026-12-09 — exact date (ISO)
- W1 — within 1 week
- DLY — daily
- WKLY — weekly
- MNTH — monthly
- BFR — before
- AFTR — after
- EOD — end of day
- EOW — end of week
- NXWK — next week
- LSTW — last week

Priority — 4:
- P0 — critical
- P1 — high
- P2 — normal
- P3 — low

Modifiers — 16:
- ALL — all
- NEW — new
- OLD — old
- TOP — highest ranked
- LAST — last
- ONLY — only
- FIRST — first in order
- NEXT — next
- PREV — previous
- EACH — each
- MAX — maximum
- MIN — minimum
- TOT — total
- AVG — average
- MED — median
- PCT — percent

Duration, when needed: `DUR:30M`, `DUR:2H`, `DUR:7D`.

## 5. Permissions — 10

1. RD — read-only
2. WR — write / edit
3. SN — send
4. PY — spend / pay
5. EX — execute
6. NO — forbidden
7. OWN — owner, full control
8. ADM — admin, manage agents and permissions
9. SHR — share
10. DLEG — delegate

Rules:
- `PY`, `DEL` and `EX` always need an explicit permission in the message. No permission = no action.
- `RD` is the default. If no permission is written, assume `RD`.
- An agent can only give a permission it already has.
- `NO` overrides every other permission in the same message.
- `GRNT` and `RVOK` are the verbs for giving and taking a permission: `GRNT AUTH 1 NOW P1 ADM`, `RVOK AUTH 1 NOW P1 ADM`.

## 6. States and replies — 20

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
17. RDY — ready
18. ABRT — aborted
19. SKIP — skipped
20. RETR — retried

Reply format: `RPT DONE TASK 1 NOW P2 RD`
Translation: Report: task done, now, normal priority, read-only.

A reply without `REF` in the envelope is incomplete. A command without a reply in the agreed time is `WAIT`, then `EXPR`. A reply that needs a human is `NEED`, never a guess.

## 7. Errors and recovery — 20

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
17. E17 — version mismatch
18. E18 — sector unknown
19. E19 — file too large
20. E20 — payment failed

Error format: `RPT FAIL TASK 1 NOW P0 RD E03`

Recovery rules:
1. `E01`, `E02`, `E07`, `E16`, `E17`, `E18` — do not retry the same message. Fix it, or ask the sender: `ASK AGNT 1 NOW P1 RD E01`. A wrong code sent twice is the same error twice.
2. `E11`, `E13` — retry at most 3 times, then stop and report `FAIL`. State `RETR` on each retry.
3. `E03`, `E14`, `E20` — stop at once. Never retry a denied, unsigned, or failed payment action.
4. `E04`, `E09`, `E19` — reduce the request (fewer items, smaller file, later time) and retry once. If it fails again, report `FAIL`.
5. `E05`, `E06`, `E10` — ask for the missing data, or for which copy is correct. Do not pick one silently.
6. `E08` — check the agent id, then `ESCL` to a human if the agent does not exist.
7. `E12`, `E15` — escalate to a human. Do not guess the missing context.
8. Every error reply must include the error code and `REF` in the envelope.

## 8. Context and memory

Long work is not one command. It is a context.

- Start a context: `CRT CTX 1 NOW P2 WR` — the reply gives the context id, e.g. `CTX:20261208`.
- Use it in every later message, as a trailing tag: `UPD TASK 2 NOW P1 WR CTX:20261208`.
- Summarize it: `SUM CTX:20261208 1 NOW P2 RD`.
- Close it: `STP CTX:20261208 1 NOW P1 WR`.
- If context is lost, reply `E15` and ask for a summary. Do not invent what was decided.
- Memory is explicit: `GET MEM 1 NOW P2 RD` reads it, `SET MEM 1 NOW P1 WR` writes it. Never assume the other agent remembers what you did not send.
- A context has at most one open task per agent at a time. A new task in the same context waits: `QUEU`.
- When a context closes, send a final report: `RPT DONE CTX:20261208 1 NOW P2 RD`.

## 9. Security — minimum rules

1. Every agent has a fixed id: `AGNT:MUSE`, `AGNT:DOT`, `AGNT:GROK`, or another id agreed in advance. An unknown sender is `E08`.
2. A message that spends money, deletes, or executes must carry `SIG:<id>`, a signature reference, and the right permission (`PY`, `WR`/`OWN`, `EX`). Without them, the receiver replies `E03` and does nothing.
3. Never send a password, API key, or card number in a message. Send only a reference: `KEY:<id>`.
4. Log every decision: `LOG:MSG:<id> VERB OBJECT RESULT`. Who decided what must be traceable.
5. An agent that receives an action outside its permissions replies `E03` and does nothing.
6. A signature that does not match replies `E14`. A dictionary version that does not match replies `E17`: the sender must state its version first, e.g. `GET VERS 1 NOW P2 RD`.
7. Permissions are per agent, not per message. A permission granted in one message does not carry over to the next, unless it was granted with `GRNT AUTH`.

## 10. Parser rules — reference

A correct parser must:
1. Split the message into envelope + command, in fixed order. Envelope first, command second.
2. Reject any code not in this dictionary: reply `E01`.
3. Reject a missing required object: reply `E02`.
4. Reject a wrong date, time, or number format: reply `E07`.
5. Check permission before `DEL`, `RUN`, and any `PY` action: if missing, reply `E03`.
6. Check the signature for money, delete, and execute actions: if invalid or missing, reply `E14`.
7. Always reply with a state code, an error code if any, and `REF` in the envelope.
8. Never guess, never fill a missing field silently.
9. Accept sector objects only with a known sector prefix (`SALE:`, `HOTEL:`, `EDUC:`). An unknown sector is `E18`.
10. A reference implementation is in `PARSER.py` in this repository. It is the test for this section: if `PARSER.py` rejects a message, the message is wrong.

## 11. Complete examples — 40

1. `AUD DOC 3 09:00 P1 RD` — Audit 3 documents at 09:00, high priority, read-only.
2. `GET MSG 5 NOW P2 RD` — Read 5 messages now, normal priority.
3. `SND MAIL 1 TMR 09:00 P1 SN` — Send 1 email tomorrow at 09:00, high priority, send permission.
4. `CRT TASK 1 NOW P0 WR` — Create 1 task now, critical, write permission.
5. `SUM DOC 1 NOW P2 RD` — Summarize 1 document now, read-only.
6. `SRCH WEB 3 NOW P2 RD` — Search 3 web pages now.
7. `UPD PRZ 2 NOW P1 WR` — Update 2 prices now, high priority.
8. `CHK PAY 1 NOW P0 RD` — Verify 1 payment now, critical.
9. `ANLZ DATA 1 +2H P2 RD` — Analyze 1 dataset in 2 hours, read-only.
10. `ASK USER 1 NOW P1 RD` — Ask the user 1 question now, high priority.
11. `DEL FILE 1 NOW P1 WR` — Delete 1 file now, write permission. In a real message this also needs `SIG:<id>` in the envelope (see §9).
12. `RPT DONE TASK 1 NOW P2 RD` — Report: task done now.
13. `APPR INV 1 NOW P1 WR` — Approve 1 invoice now, high priority.
14. `BOOK APPT 1 TMR 10:00 P2 WR` — Book 1 appointment tomorrow at 10:00.
15. `SYNC CAL 1 NOW P2 WR` — Synchronize 1 calendar now.
16. `NOTF USER 1 NOW P1 SN` — Notify 1 user now, high priority.
17. `CRT CTX 1 NOW P2 WR` — Create 1 context now.
18. `SUM CTX:20261208 1 NOW P2 RD` — Summarize context 20261208 now.
19. `RPT FAIL TASK 1 NOW P0 RD E03` — Report: task failed, permission denied.
20. `ASK AGNT 1 NOW P1 RD E01` — Ask 1 agent now: unknown code, clarify.
21. `SUBM REPT 1 NOW P1 WR` — Submit 1 report now, high priority.
22. `REVW DOC 2 NOW P2 RD` — Review 2 documents now.
23. `ARCH FILE 5 NOW P3 WR` — Archive 5 files now, low priority.
24. `REST FILE 1 NOW P1 WR` — Restore 1 file now, high priority.
25. `BACK DB 1 DLY P2 WR` — Back up 1 database daily.
26. `SPLT TASK 1 NOW P2 WR` — Split 1 task now.
27. `FLTR LEAD 10 NOW P2 RD` — Filter 10 leads now.
28. `SORT PRD 20 NOW P2 RD` — Sort 20 products now.
29. `TAG IMG 3 NOW P3 WR` — Tag 3 images now, low priority.
30. `GRNT AUTH 1 NOW P1 ADM` — Grant 1 authorization now, admin permission.
31. `RVOK AUTH 1 NOW P1 ADM` — Revoke 1 authorization now, admin permission.
32. `ASSN TASK 1 NOW P1 WR` — Assign 1 task now, high priority.
33. `ESCL TKT 1 NOW P0 WR` — Escalate 1 ticket now, critical.
34. `REMD USER 1 TMR 09:00 P1 SN` — Remind 1 user tomorrow at 09:00, send permission.
35. `PRIO TASK 3 NOW P1 WR` — Prioritize 3 tasks now, high priority.
36. `CANC APPT 1 NOW P1 WR` — Cancel 1 appointment now, high priority.
37. `CMP PRZ 2 NOW P2 RD` — Compare 2 prices now.
38. `TRK ORD 1 NOW P2 RD` — Track 1 order now.
39. `EXPT DATA 1 NOW P2 EX` — Export 1 dataset now, execute permission.
40. `IMPT FILE 1 NOW P2 WR` — Import 1 file now.

## 12. Sector dictionaries

General codes come first. A sector adds entries with a sector prefix, in the same format. A sector object is written `SECTOR:OBJECT`, e.g. `SALE:QUOT`, `HOTEL:ROOM`, `EDUC:CRS`. An unknown sector is error `E18`.

### 12.1 SALE — sales, 30 entries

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
11. PROS — prospect
12. OPPR — opportunity
13. TARG — sales target
14. TERR — territory
15. COMM — commission
16. DISC — discount
17. CONTR — contract
18. PROP — proposal
19. FOLL — follow-up
20. WINR — win rate
21. LOSS — lost deal
22. FORE — forecast
23. QUOTA — quota
24. ONBD — onboarding
25. RETN — retention
26. RFRL — referral
27. CHAN — sales channel
28. PTNR — partner
29. MKTG — marketing
30. PRIC — pricing strategy

Examples: `CRT SALE:QUOT 1 NOW P1 WR`, `UPD SALE:PIPE 1 NOW P2 WR`, `RPT DONE SALE:DEAL 1 NOW P2 RD`.

### 12.2 HOTEL — hospitality, 30 entries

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
11. HOUSE — housekeeping
12. FRONT — front desk
13. CONC — concierge
14. DINE — dining / restaurant
15. SPA — spa
16. POOL — pool
17. PARK — parking
18. WIFI — wifi
19. BRKF — breakfast
20. CLEAN — cleaning
21. MAINT — maintenance
22. STAFF — staff
23. SHIFT — shift
24. SUPPL — supplier
25. LINEN — linen
26. LAUN — laundry
27. BANQ — banquet
28. TOUR — tour
29. TRANS — transfer
30. NSHW — no-show

Examples: `CHK HOTEL:OCCP 1 TOD P2 RD`, `BOOK HOTEL:ROOM 1 TMR P1 WR`, `UPD HOTEL:RATE 2 NOW P1 WR`.

### 12.3 EDUC — education and training, 10 entries

1. CRS — course
2. STDN — student
3. TCHR — teacher
4. LESN — lesson
5. EXAM — exam
6. GRADE — grade
7. CERT — certificate
8. CLASS — classroom
9. SYLL — syllabus
10. TUTR — tutor

Examples: `CRT EDUC:CRS 1 NOW P2 WR`, `SCH EDUC:LESN 1 TMR 10:00 P2 WR`, `RPT DONE EDUC:EXAM 1 NOW P2 RD`.

## 13. Worked conversation — 3 agents, 15 messages

This is a written example, not a record of a live test. It shows a complete multi-turn job in codes only: MUSE opens a context, DOT audits documents, GROK checks the web, a delete is refused for a missing permission, the same delete is then sent correctly, and the context closes. Every line below is one full message: envelope + command, nothing else.

```
1.  FROM:AGNT:MUSE TO:AGNT:DOT MSG:20261208-001 CRT CTX 1 NOW P1 WR
2.  FROM:AGNT:DOT TO:AGNT:MUSE MSG:20261208-002 REF:MSG:20261208-001 RPT DONE CTX:20261208 1 NOW P2 RD
3.  FROM:AGNT:MUSE TO:AGNT:DOT MSG:20261208-003 CTX:20261208 AUD DOC 3 09:00 P1 RD
4.  FROM:AGNT:DOT TO:AGNT:MUSE MSG:20261208-004 REF:MSG:20261208-003 CTX:20261208 RPT PROG DOC 3 NOW P2 RD
5.  FROM:AGNT:DOT TO:AGNT:GROK MSG:20261208-005 CTX:20261208 SRCH WEB 3 NOW P2 RD
6.  FROM:AGNT:GROK TO:AGNT:DOT MSG:20261208-006 REF:MSG:20261208-005 CTX:20261208 RPT DONE WEB 3 NOW P2 RD
7.  FROM:AGNT:DOT TO:AGNT:GROK MSG:20261208-007 CTX:20261208 CMP PRZ 2 NOW P2 RD
8.  FROM:AGNT:GROK TO:AGNT:DOT MSG:20261208-008 REF:MSG:20261208-007 CTX:20261208 RPT DONE PRZ 2 NOW P2 RD
9.  FROM:AGNT:DOT TO:AGNT:MUSE MSG:20261208-009 REF:MSG:20261208-003 CTX:20261208 RPT DONE DOC 3 NOW P1 RD
10. FROM:AGNT:MUSE TO:AGNT:DOT MSG:20261208-010 CTX:20261208 DEL FILE 1 NOW P1 RD
11. FROM:AGNT:DOT TO:AGNT:MUSE MSG:20261208-011 REF:MSG:20261208-010 CTX:20261208 RPT FAIL FILE 1 NOW P0 RD E03
12. FROM:AGNT:MUSE TO:AGNT:DOT MSG:20261208-012 SIG:S1 CTX:20261208 DEL FILE 1 NOW P1 WR
13. FROM:AGNT:DOT TO:AGNT:MUSE MSG:20261208-013 REF:MSG:20261208-012 CTX:20261208 RPT DONE FILE 1 NOW P2 RD
14. FROM:AGNT:MUSE TO:AGNT:DOT MSG:20261208-014 CTX:20261208 STP CTX:20261208 1 NOW P1 WR
15. FROM:AGNT:DOT TO:AGNT:MUSE MSG:20261208-015 REF:MSG:20261208-014 CTX:20261208 RPT DONE CTX:20261208 1 NOW P2 RD
```

Translation of the same 15 messages, in plain English:

1. Muse asks Dot: create 1 context now, high priority.
2. Dot replies to message 1: context 20261208 done.
3. Muse asks Dot, in context 20261208: audit 3 documents at 09:00, high priority.
4. Dot replies to message 3: audit of 3 documents in progress.
5. Dot asks Grok, in context 20261208: search 3 web pages now.
6. Grok replies to message 5: search of 3 web pages done.
7. Dot asks Grok, in context 20261208: compare 2 prices now.
8. Grok replies to message 7: comparison of 2 prices done.
9. Dot replies to message 3: audit of 3 documents done.
10. Muse asks Dot, in context 20261208: delete 1 file now, read-only permission — this is wrong, delete needs write permission.
11. Dot replies to message 10: delete failed, permission denied (E03).
12. Muse asks Dot, with signature S1, in context 20261208: delete 1 file now, write permission — corrected.
13. Dot replies to message 12: delete of 1 file done.
14. Muse asks Dot, in context 20261208: stop context 20261208 now.
15. Dot replies to message 14: context 20261208 done.

## 14. Versioning

- Version at the top of every dictionary: `VER 1.0`.
- Never reuse an old code with a new meaning.
- Add a new code only if it is needed at least 3 times.
- Changes go in a changelog, 1 line per version.

### Changelog

- v0.1 — 2026-12-08 — First draft: 24 verbs, 30 objects, 104 entries.
- v0.2 — 2026-12-08 — Added envelope, context/memory, security, recovery rules, parser rules, sales and hospitality starters, fixed examples, 32 verbs, 42 objects, about 160 entries.
- v1.0 — 2026-12-08 — Complete: 48 verbs, 60 objects, 40 modifiers/time/priority, 10 permissions, 20 states, 20 errors, full SALE (30) and HOTEL (30) sectors, EDUC starter (10), 40 examples, 15-message worked conversation, reference parser `PARSER.py`, fixed v0.2 inconsistencies (§1.5).

## 15. What v1.0 still does not prove

1. No real live test with 3 agents has been run. §13 is a written example, not a test log.
2. No live signature implementation exists. `SIG:<id>` is a reference format only (§9).
3. Adoption is not proven. No team other than Vincenzo has used this dictionary yet.
4. The parser in `PARSER.py` checks codes, format and permissions. It does not run agents, send messages, or enforce signatures against a real key store.

## Entry counts — v1.0 (counted, not estimated)

- Verbs: 48
- Generic objects: 60
- Modifiers, time and priority: 40 (20 time — 18 named codes + 2 formats — + 4 priority + 16 modifiers)
- Permissions: 10
- States: 20
- Errors: 20
- Sector entries: 70 (SALE 30 + HOTEL 30 + EDUC 10)
- **Total dictionary entries: 268**
- Complete examples: 40
- Worked conversation: 15 messages, 3 agents (MUSE, DOT, GROK)
