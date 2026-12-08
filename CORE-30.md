# Agentic Dictionary — Core 30

**Author:** Vincenzo Proto
**Version:** 1.0
**Date:** 2026-12-08
**License:** MIT

Learn these 30 codes first. The full dictionary has 268 entries, but an agent does not need them all in its head. These 30 cover most daily work. The rest lives in `PARSER.py` and in `DICTIONARY-EN.md`, and is translated when needed.

Grammar, as in the full dictionary:

`VERB OBJECT [NUMBER] [TIME] [PRIORITY] [PERMISSION] [REF]`

Envelope, always first:

`FROM:AGNT:ID TO:AGNT:ID MSG:ID REF:MSG:ID`

## Verbs — 12

1. AUD — Audit / check
2. GET — Get / read
3. SET — Set
4. UPD — Update
5. CRT — Create
6. DEL — Delete
7. SND — Send
8. RPT — Report
9. SUM — Summarize
10. SRCH — Search
11. ASK — Ask
12. ANS — Answer

## Objects — 10

1. DOC — document
2. MSG — message
3. TASK — task
4. USER — user
5. DATA — data
6. MAIL — email
7. CAL — calendar
8. FILE — file
9. NOTE — note
10. CTX — context

## Time and priority — 4

1. NOW — now
2. TMR — tomorrow
3. P1 — high priority
4. P2 — normal priority

## Permissions — 2

1. RD — read-only
2. WR — write / edit

## States — 2

1. DONE — done
2. FAIL — failed

Total: 12 + 10 + 4 + 2 + 2 = 30 codes.

## Examples — 5

1. `AUD DOC 3 09:00 P1 RD` — Audit 3 documents at 09:00, high priority, read-only.
2. `GET MSG 5 NOW P2 RD` — Read 5 messages now, normal priority.
3. `CRT TASK 1 NOW P1 WR` — Create 1 task now, high priority.
4. `SND MAIL 1 TMR 09:00 P1 WR` — Send 1 email tomorrow at 09:00.
5. `RPT DONE TASK 1 NOW P2 RD` — Report: task done now.

## Rule

If a code is not in Core 30, do not guess it. Ask the parser, or reply `E01` — unknown code — and ask the sender to clarify.
