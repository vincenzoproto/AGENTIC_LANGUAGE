# Agentic Dictionary

A general, compact dictionary for agents working together.

Author: Vincenzo Proto
Version: 0.1
Date: 2026-12-08
License: MIT

## What it is

A short, token-efficient language for agents: fixed-position codes, 2–4 letters, uppercase, letters and numbers as we know them.

Instead of a long sentence, an agent sends:

`AUD DOC 3 09:00 P1 RD`

That means: audit 3 documents at 09:00, high priority, read-only.

## Files

- `DICTIONARY-EN.md` — General Agentic Dictionary, complete English version, v0.1
- `LICENSE` — MIT License

## Grammar

`VERB OBJECT [NUMBER] [TIME] [PRIORITY] [PERMISSION]`

- One code = one meaning, always.
- Fixed position: if a field is missing, skip it, but the other fields do not change position.
- Specific object: `OBJECT:ID`, e.g. `DOC:123`, `USER:45`.
- No whole words, no synonyms.
- Every reply uses the same status codes.

## Contents — v0.1

About 104 entries:
- 24 verbs / actions
- 30 generic objects
- 20 modifiers, time and priority codes
- 6 permissions
- 12 states and replies
- 12 errors
- 12 complete examples

## What is missing for v1.0

1. Real test with 3 agents exchanging at least 50 messages without errors.
2. A reference parser that translates code ↔ English and rejects wrong codes.
3. Handling of context, memory and long conversations, not only single commands.
4. Security: sender signature, permissions per agent, log of who decided what.
5. Complete sector dictionaries, at least 2 sectors, e.g. sales and hospitality.
6. Real error and recovery cases, not only the E01–E12 list.
7. Adoption: at least one other team using it for 2 weeks and giving feedback.

## Citation

Vincenzo Proto (2026). General Agentic Dictionary, v0.1.
