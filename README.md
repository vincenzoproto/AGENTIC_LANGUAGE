# Agentic Dictionary

A general, compact dictionary for agents working together — a complete, universal language any agent can use.

Author: Vincenzo Proto
Version: 1.0
Date: 2026-12-08
License: MIT

## What it is

A short, token-efficient language for agents: fixed-position codes, 2–4 letters, uppercase, letters and numbers as we know them.

Instead of a long sentence, an agent sends:

`FROM:AGNT:MUSE TO:AGNT:DOT MSG:20261208-014 AUD DOC 3 09:00 P1 RD`

That means: Muse asks Dot to audit 3 documents at 09:00, high priority, read-only.

## Files

- `DICTIONARY-EN.md` — General Agentic Dictionary, complete English version, v1.0
- `CORE-30.md` — The 30 most-used codes. Learn these first; the rest is translated by the parser.
- `CONTRIBUTING.md` — How to try it for 2 weeks and propose an improvement.
- `PARSER.py` — Working reference parser in Python, no external dependencies
- `LICENSE` — MIT License

## How to use it — in 5 lines

1. Read `DICTIONARY-EN.md` once, or give it to your agent as its language file.
2. Send every message as envelope + command: `FROM:AGNT:YOU TO:AGNT:OTHER MSG:20261208-001 VERB OBJECT ...`.
3. Use only codes from the dictionary — one code, one meaning, fixed position.
4. Reply with `RPT <STATE> ...` and `REF:MSG:<id>` to the original message.
5. Test a message first with `python3 PARSER.py "AUD DOC 3 09:00 P1 RD"` — if the parser rejects it, the message is wrong.

## Contents — v1.0

Total dictionary entries: **268**
- 48 verbs / actions
- 60 generic objects
- 40 modifiers, time and priority codes (20 time — 18 named codes + 2 formats — 4 priority, 16 modifiers)
- 10 permissions
- 20 states and replies
- 20 errors, with recovery rules
- 70 sector entries: SALE 30, HOTEL 30, EDUC 10
- 40 complete examples
- 15-message worked conversation between 3 agents (MUSE, DOT, GROK), including a refused action and its correction

New in v1.0: 48 verbs and 60 objects (was 32 / 42), full SALE and HOTEL sector dictionaries (was 10 each), EDUC starter, message envelope, context and memory rules, security rules, error recovery, parser rules, 40 examples, a worked 3-agent conversation, and the reference parser `PARSER.py`. v0.2 inconsistencies fixed: `REF` is envelope-only, `TOP` / `FIRST` now have different meanings, `REST` and `PART` code collisions removed.

## The parser

`PARSER.py` parses envelope + command, validates codes against the v1.0 lists, rejects unknown codes (E01), missing object (E02), wrong format (E07) and missing permission for DEL / RUN / PY actions (E03), translates a valid command to plain English, and translates a simple English command back to code.

Run it with no arguments for the demo: 5 valid messages accepted, 3 invalid messages rejected (E01, E02, E03), plus an extra wrong-format check (E07) and an English-to-code round trip. Demo result: PASS.

## What v1.0 still does not prove

1. No real live test with 3 agents has been run. The 15-message conversation in the dictionary is a written example, not a test log.
2. No live signature implementation exists. `SIG:<id>` is a reference format only; the parser checks its format, not a real key store.
3. Adoption is not proven. No team other than Vincenzo has used this dictionary yet.
4. The parser checks codes, format and permissions. It does not run agents or send messages.

## Citation

Vincenzo Proto (2026). General Agentic Dictionary, v1.0.

Author page: https://muse.ai/s/vincenzo-proto-tecnologia-e-2acf62f8-xfv79uz7xlrgxp/3bteJN0Dby00eNw2tYQZAKXvfOpaGjTGyOPSlfETDwc
