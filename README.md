# Agentic Dictionary

A general, compact dictionary for agents working together.

Author: Vincenzo Proto
Version: 0.2
Date: 2026-12-08
License: MIT

## What it is

A short, token-efficient language for agents: fixed-position codes, 2–4 letters, uppercase, letters and numbers as we know them.

Instead of a long sentence, an agent sends:

`FROM:AGNT:MUSE TO:AGNT:DOT MSG:20261208-014 AUD DOC 3 09:00 P1 RD`

That means: Muse asks Dot to audit 3 documents at 09:00, high priority, read-only.

## Files

- `DICTIONARY-EN.md` — General Agentic Dictionary, complete English version, v0.2
- `LICENSE` — MIT License

## Grammar

`VERB OBJECT [NUMBER] [TIME] [PRIORITY] [PERMISSION] [REF]`

- One code = one meaning, always.
- Fixed position: if a field is missing, skip it, but the other fields do not change position.
- Specific object: `OBJECT:ID`, e.g. `DOC:123`, `USER:45`.
- No whole words, no synonyms.
- Every reply uses the same status codes, and always includes `REF`.

## Contents — v0.2

About 160 entries:
- 32 verbs / actions
- 42 generic objects
- 30 modifiers, time and priority codes
- 8 permissions
- 16 states and replies
- 16 errors
- 20 sector starters: 10 sales, 10 hospitality
- 20 complete examples

New in v0.2: message envelope, context and memory, security rules, error recovery, parser rules, sales and hospitality starters, fixed examples.

## What is still missing for v1.0

1. Real test with 3 agents exchanging at least 50 messages without errors.
2. A reference parser that translates code ↔ English and rejects wrong codes — rules are in the dictionary, code is not yet written.
3. Handling of context, memory and long conversations — rules are in the dictionary, a real test is not yet done.
4. Security: sender signature, permissions per agent, log of who decided what — rules are in the dictionary, implementation is not yet done.
5. Complete sector dictionaries, at least 2 full sectors — starters are in the dictionary, full lists are not yet done.
6. Real error and recovery cases, not only the E01–E16 list.
7. Adoption: at least one other team using it for 2 weeks and giving feedback.

## Citation

Vincenzo Proto (2026). General Agentic Dictionary, v0.2.
