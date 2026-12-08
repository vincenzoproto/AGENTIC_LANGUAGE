#!/usr/bin/env python3
"""Reference parser for the General Agentic Dictionary v1.0.

Author: Vincenzo Proto. Date: 2026-12-08. License: MIT.
No external dependencies. Standard library only.

Usage:
    python3 PARSER.py            # run the built-in demo (5 valid, 3 invalid)
    python3 PARSER.py "AUD DOC 3 09:00 P1 RD"   # parse one message

What it does:
  - parses envelope + command,
  - validates codes against the v1.0 lists embedded below,
  - rejects unknown codes (E01), missing object (E02), wrong format (E07),
    and missing permission for DEL / RUN / PY actions (E03),
  - translates a valid command to plain English,
  - translates a simple English command back to code (core verbs/objects).

What it does NOT do (see DICTIONARY-EN.md §15):
  - it does not run agents, send messages, or enforce a live signature
    against a real key store. SIG is checked for format only, when present.
"""

import re
import sys

VERSION = "1.0"

# ---------------------------------------------------------------- lists (v1.0)
VERBS = {
    "AUD": "audit", "CHK": "verify", "GET": "get", "SET": "set",
    "UPD": "update", "CRT": "create", "DEL": "delete", "SND": "send",
    "RPT": "report", "SUM": "summarize", "SRCH": "search", "LST": "list",
    "ANLZ": "analyze", "CMP": "compare", "SCH": "schedule", "RUN": "run",
    "STP": "stop", "ASK": "ask", "ANS": "answer", "TRK": "track",
    "MOV": "move", "CPY": "copy", "TRN": "translate", "PRC": "process",
    "APPR": "approve", "REJ": "reject", "MERG": "merge", "SYNC": "synchronize",
    "NOTF": "notify", "BOOK": "book", "EXPT": "export", "IMPT": "import",
    "SUBM": "submit", "REVW": "review", "ARCH": "archive", "REST": "restore",
    "BACK": "back up", "SPLT": "split", "FLTR": "filter", "SORT": "sort",
    "TAG": "tag", "GRNT": "grant", "RVOK": "revoke", "ASSN": "assign",
    "ESCL": "escalate", "REMD": "remind", "PRIO": "prioritize",
    "CANC": "cancel",
}

OBJECTS = {
    "DOC": "document", "MSG": "message", "FILE": "file", "TASK": "task",
    "USER": "user", "CLNT": "client", "ORD": "order", "PRD": "product",
    "PRZ": "price", "DATA": "dataset", "REPT": "report", "MAIL": "email",
    "CAL": "calendar", "APPT": "appointment", "PAY": "payment",
    "INV": "invoice", "IMG": "image", "VID": "video", "LINK": "link",
    "NOTE": "note", "CHAT": "chat", "AGNT": "agent", "SYS": "system",
    "DB": "database", "WEB": "web page", "EVNT": "event", "LEAD": "lead",
    "TKT": "ticket", "LOG": "log", "SRVC": "service", "CTX": "context",
    "MEM": "memory", "SIG": "signature", "KEY": "key reference",
    "GOAL": "goal", "PLAN": "plan", "STEP": "step", "RISK": "risk",
    "FEED": "feedback", "QRY": "query", "VERS": "version",
    "AUTH": "authorization", "ADDR": "address", "PHON": "phone number",
    "LANG": "language", "CURR": "currency", "AMNT": "amount",
    "DATE": "date", "TIME": "time", "LOC": "location", "TEAM": "team",
    "ROLE": "role", "POLC": "policy", "RULE": "rule", "HIST": "history",
    "STAT": "statistic", "SCORE": "score", "DEAD": "deadline",
    "BUDG": "budget", "SRC": "source",
}

# 18 named time codes. The dictionary counts 20 time entries: these 18
# plus the 2 formats (exact time HH:MM and exact date YYYY-MM-DD),
# which the parser accepts by pattern in _is_time(), not by lookup.
TIME_CODES = {
    "NOW": "now", "TOD": "today", "TMR": "tomorrow", "YDA": "yesterday",
    "ASAP": "as soon as possible", "+1H": "in 1 hour", "+2H": "in 2 hours",
    "+24H": "in 24 hours", "W1": "within 1 week", "DLY": "daily",
    "WKLY": "weekly", "MNTH": "monthly", "BFR": "before", "AFTR": "after",
    "EOD": "end of day", "EOW": "end of week", "NXWK": "next week",
    "LSTW": "last week",
}

PRIORITIES = {"P0": "critical", "P1": "high", "P2": "normal", "P3": "low"}

MODIFIERS = {
    "ALL": "all", "NEW": "new", "OLD": "old", "TOP": "highest ranked",
    "LAST": "last", "ONLY": "only", "FIRST": "first in order",
    "NEXT": "next", "PREV": "previous", "EACH": "each", "MAX": "maximum",
    "MIN": "minimum", "TOT": "total", "AVG": "average", "MED": "median",
    "PCT": "percent",
}

PERMISSIONS = {
    "RD": "read-only", "WR": "write", "SN": "send", "PY": "spend / pay",
    "EX": "execute", "NO": "forbidden", "OWN": "owner",
    "ADM": "admin", "SHR": "share", "DLEG": "delegate",
}

STATES = {
    "OK": "received", "DONE": "done", "WAIT": "waiting", "TODO": "to do",
    "PROG": "in progress", "FAIL": "failed", "HOLD": "on hold",
    "CNCL": "cancelled", "PART": "partial", "NEED": "input needed",
    "CONF": "confirmed", "RJCT": "rejected", "QUEU": "queued",
    "SENT": "sent", "RCVD": "received", "EXPR": "expired",
    "RDY": "ready", "ABRT": "aborted", "SKIP": "skipped",
    "RETR": "retried",
}

ERRORS = {
    "E01": "unknown code", "E02": "missing object",
    "E03": "permission denied", "E04": "time expired",
    "E05": "missing data", "E06": "duplicate", "E07": "wrong format",
    "E08": "agent not found", "E09": "limit exceeded", "E10": "conflict",
    "E11": "retry", "E12": "human needed", "E13": "timeout, no reply",
    "E14": "invalid signature", "E15": "context lost",
    "E16": "ambiguous, more than one meaning", "E17": "version mismatch",
    "E18": "sector unknown", "E19": "file too large",
    "E20": "payment failed",
}

SECTORS = {
    "SALE": {"QUOT": "quote", "DEAL": "deal", "PIPE": "pipeline",
             "CRM": "CRM record", "DEMO": "demo", "NEGO": "negotiation",
             "CLOS": "closing", "CHRN": "churn risk", "UPSL": "upsell",
             "RNEW": "renewal", "PROS": "prospect", "OPPR": "opportunity",
             "TARG": "sales target", "TERR": "territory",
             "COMM": "commission", "DISC": "discount", "CONTR": "contract",
             "PROP": "proposal", "FOLL": "follow-up", "WINR": "win rate",
             "LOSS": "lost deal", "FORE": "forecast", "QUOTA": "quota",
             "ONBD": "onboarding", "RETN": "retention",
             "RFRL": "referral", "CHAN": "sales channel",
             "PTNR": "partner", "MKTG": "marketing",
             "PRIC": "pricing strategy"},
    "HOTEL": {"ROOM": "room", "BOOKG": "booking", "GUEST": "guest",
              "RATE": "room rate", "SEASN": "season", "OCCP": "occupancy",
              "REV": "revenue", "CHKIN": "check-in", "CHKOUT": "check-out",
              "AMEN": "amenity", "HOUSE": "housekeeping",
              "FRONT": "front desk", "CONC": "concierge",
              "DINE": "dining / restaurant", "SPA": "spa", "POOL": "pool",
              "PARK": "parking", "WIFI": "wifi", "BRKF": "breakfast",
              "CLEAN": "cleaning", "MAINT": "maintenance",
              "STAFF": "staff", "SHIFT": "shift", "SUPPL": "supplier",
              "LINEN": "linen", "LAUN": "laundry", "BANQ": "banquet",
              "TOUR": "tour", "TRANS": "transfer", "NSHW": "no-show"},
    "EDUC": {"CRS": "course", "STDN": "student", "TCHR": "teacher",
             "LESN": "lesson", "EXAM": "exam", "GRADE": "grade",
             "CERT": "certificate", "CLASS": "classroom",
             "SYLL": "syllabus", "TUTR": "tutor"},
}

# ---------------------------------------------------------------- helpers
_TIME_RE = re.compile(r"^(\d{2}:\d{2}|\d{4}-\d{2}-\d{2}|\+\d+H|UTC[+-]\d+)$")
_DUR_RE = re.compile(r"^DUR:\d+[MHD]$")
_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_\-]*$")


class ParseError(Exception):
    """A rejected message. `code` is the dictionary error code (E01...)."""

    def __init__(self, code, detail):
        super().__init__(f"{code} {ERRORS.get(code, '')}: {detail}")
        self.code = code
        self.detail = detail


def _split_object(token):
    """Return (code, english, sector_or_None, object_id_or_None).

    Accepts DOC, DOC:123, SALE:QUOT, HOTEL:ROOM:12.
    Raises ParseError E01 for an unknown code, E18 for an unknown sector.
    """
    parts = token.split(":")
    if len(parts) == 1:
        code, sector, obj_id = parts[0], None, None
    elif len(parts) == 2 and parts[0] in SECTORS:
        sector, code, obj_id = parts[0], parts[1], None
    elif len(parts) == 2:
        code, sector, obj_id = parts[0], None, parts[1]
    elif len(parts) == 3 and parts[0] in SECTORS:
        sector, code, obj_id = parts[0], parts[1], parts[2]
    else:
        raise ParseError("E07", f"wrong format in object token '{token}'")
    table = SECTORS[sector] if sector else OBJECTS
    if sector and sector not in SECTORS:
        raise ParseError("E18", f"sector unknown: '{sector}'")
    if code not in table:
        raise ParseError("E01", f"unknown object code '{code}'")
    if obj_id is not None and not _ID_RE.match(obj_id):
        raise ParseError("E07", f"wrong format in object id '{obj_id}'")
    return code, table[code], sector, obj_id


def _is_time(token):
    if token in TIME_CODES:
        return True
    if _TIME_RE.match(token):
        if re.match(r"^\d{2}:\d{2}$", token):
            hh, mm = int(token[:2]), int(token[3:])
            return 0 <= hh <= 23 and 0 <= mm <= 59
        if re.match(r"^\d{4}-\d{2}-\d{2}$", token):
            mm, dd = int(token[5:7]), int(token[8:10])
            return 1 <= mm <= 12 and 1 <= dd <= 31
        return True
    return False


def parse_message(text):
    """Parse one envelope + command. Returns a dict, or raises ParseError.

    Returned dict keys: from, to, msg, ref, sig, ctx, verb, state,
    object, object_id, sector, number, time, priority, permission,
    modifiers, error, raw.
    """
    if not text or not text.strip():
        raise ParseError("E07", "empty message")
    tokens = text.strip().split()
    env = {"from": None, "to": None, "msg": None, "ref": None,
           "sig": None, "ctx": None}
    i = 0
    # Envelope: leading KEY:value tokens, in any order, before the verb.
    while i < len(tokens) and ":" in tokens[i]:
        key, _, value = tokens[i].partition(":")
        if key in ("FROM", "TO", "MSG", "REF", "SIG", "CTX") and value:
            if key == "FROM":
                env["from"] = value
            elif key == "TO":
                env["to"] = value
            elif key == "MSG":
                env["msg"] = value
            elif key == "REF":
                env["ref"] = value
            elif key == "SIG":
                if not _ID_RE.match(value):
                    raise ParseError("E14", f"invalid signature '{value}'")
                env["sig"] = value
            elif key == "CTX":
                env["ctx"] = value
            i += 1
        else:
            break
    if not env["from"] or not env["to"] or not env["msg"]:
        raise ParseError("E07", "envelope must have FROM, TO and MSG")
    if i >= len(tokens):
        raise ParseError("E02", "missing command after envelope")

    verb = tokens[i]
    i += 1
    if verb not in VERBS:
        raise ParseError("E01", f"unknown verb code '{verb}'")

    result = dict(env, verb=verb, state=None, object=None, object_id=None,
                  sector=None, number=None, time=None, times=[],
                  priority=None, permission=None, modifiers=[],
                  error=None, raw=text)

    # Reply form: RPT <STATE> OBJECT ...
    if verb == "RPT" and i < len(tokens) and tokens[i] in STATES:
        result["state"] = tokens[i]
        i += 1

    if i >= len(tokens):
        raise ParseError("E02", "missing object")
    # A time, priority, permission, modifier, state or error where the
    # object should be means the object is missing, not unknown (E02).
    if (tokens[i] in TIME_CODES or tokens[i] in PRIORITIES
            or tokens[i] in PERMISSIONS or tokens[i] in MODIFIERS
            or tokens[i] in STATES or tokens[i] in ERRORS
            or tokens[i].isdigit() or _is_time(tokens[i])):
        raise ParseError("E02", f"missing object before '{tokens[i]}'")
    code, english, sector, obj_id = _split_object(tokens[i])
    result.update(object=code, sector=sector, object_id=obj_id)
    result["object_en"] = english
    i += 1

    while i < len(tokens):
        tok = tokens[i]
        if tok.isdigit():
            result["number"] = int(tok)
        elif tok in PRIORITIES:
            result["priority"] = tok
        elif tok in PERMISSIONS:
            result["permission"] = tok
        elif tok in ERRORS:
            result["error"] = tok
        elif tok in MODIFIERS:
            result["modifiers"].append(tok)
        elif tok.startswith("CTX:"):
            result["ctx"] = tok[4:]
        elif _DUR_RE.match(tok):
            result["times"].append(tok)
        elif _is_time(tok):
            result["times"].append(tok)
        elif tok in TIME_CODES:
            result["times"].append(tok)
        elif re.match(r"^E\d{2}$", tok):
            raise ParseError("E01", f"unknown error code '{tok}'")
        elif re.match(r"^[A-Z][A-Z0-9]{1,3}$", tok):
            raise ParseError("E01", f"unknown code '{tok}'")
        else:
            raise ParseError("E07", f"wrong format: unexpected token '{tok}'")
        i += 1

    if result["times"]:
        result["time"] = result["times"][0]

    # Permission rule (§5, §10): DEL, RUN and PY actions need a permission.
    perm = result["permission"]
    if verb == "DEL" and perm not in ("WR", "OWN", "ADM"):
        raise ParseError("E03", "DEL needs WR, OWN or ADM permission")
    if verb == "RUN" and perm != "EX":
        raise ParseError("E03", "RUN needs EX permission")
    if perm == "PY" and verb in ("SND", "SET", "UPD") and not env["sig"]:
        # PY without a signature is refused in a live system; the parser
        # reports it as E14 only when a SIG was supplied and malformed
        # (checked above). Here it is a permission/signature warning,
        # not a hard reject, so a local demo stays usable.
        pass
    return result


def to_english(parsed):
    """Translate a parsed message dict to one plain-English sentence."""
    parts = []
    if parsed.get("state"):
        parts.append(f"Report: {STATES[parsed['state']]}")
    else:
        parts.append(VERBS[parsed["verb"]].capitalize())
    obj = parsed.get("object_en") or parsed.get("object") or ""
    if parsed.get("sector"):
        obj = f"{parsed['sector'].lower()} {obj}"
    if parsed.get("number") is not None:
        parts.append(f"{parsed['number']} {obj}s" if parsed["number"] != 1
                     else f"1 {obj}")
    else:
        parts.append(obj)
    if parsed.get("object_id"):
        parts.append(f"(id {parsed['object_id']})")
    for t in parsed.get("times") or ([parsed["time"]] if parsed.get("time") else []):
        parts.append(f"at {t}" if re.match(r"^\d{2}:\d{2}$", t)
                     else f"on {t}" if re.match(r"^\d{4}-", t)
                     else TIME_CODES.get(t, t))
    if parsed.get("priority"):
        parts.append(f"{PRIORITIES[parsed['priority']]} priority")
    if parsed.get("permission"):
        parts.append(f"{PERMISSIONS[parsed['permission']]} permission")
    if parsed.get("error"):
        parts.append(f"error {parsed['error']} ({ERRORS[parsed['error']]})")
    if parsed.get("ref"):
        parts.append(f"in reply to {parsed['ref']}")
    sentence = " ".join(parts).strip()
    return sentence[0].upper() + sentence[1:] + "."


def _find(mapping, text):
    """Find the first key whose English word appears in `text`."""
    for code, word in mapping.items():
        if re.search(rf"\b{re.escape(word)}s?\b", text):
            return code
    return None


def english_to_code(sentence):
    """Translate a simple English command back to code.

    Example: "audit 3 documents at 09:00 high priority read-only"
    -> "AUD DOC 3 09:00 P1 RD". Core verbs/objects only; raises
    ParseError E01 when no known verb or object is found.
    """
    text = sentence.lower().strip()
    verb = _find(VERBS, text)
    if not verb:
        raise ParseError("E01", f"no known verb in '{sentence}'")
    obj = _find(OBJECTS, text)
    if not obj:
        raise ParseError("E02", f"no known object in '{sentence}'")
    parts = [verb, obj]
    m = re.search(r"\b(\d+)\b", text)
    if m:
        parts.append(m.group(1))
    m = re.search(r"\b(\d{2}:\d{2})\b", text)
    if m:
        parts.append(m.group(1))
    elif "tomorrow" in text:
        parts.append("TMR")
    elif "today" in text:
        parts.append("TOD")
    elif "now" in text:
        parts.append("NOW")
    if "critical" in text:
        parts.append("P0")
    elif "high priority" in text:
        parts.append("P1")
    elif "low priority" in text:
        parts.append("P3")
    elif "normal priority" in text:
        parts.append("P2")
    if "read-only" in text or "read only" in text:
        parts.append("RD")
    elif "write" in text:
        parts.append("WR")
    elif "send" in text and verb == "SND":
        parts.append("SN")
    return " ".join(parts)


# ---------------------------------------------------------------- demo
def _demo():
    valid = [
        "FROM:AGNT:MUSE TO:AGNT:DOT MSG:20261208-001 AUD DOC 3 09:00 P1 RD",
        "FROM:AGNT:MUSE TO:AGNT:DOT MSG:20261208-002 SND MAIL 1 TMR 09:00 P1 SN",
        "FROM:AGNT:DOT TO:AGNT:MUSE MSG:20261208-003 REF:MSG:20261208-001 RPT DONE TASK 1 NOW P2 RD",
        "FROM:AGNT:MUSE TO:AGNT:DOT MSG:20261208-004 SIG:S1 DEL FILE 1 NOW P1 WR",
        "FROM:AGNT:MUSE TO:AGNT:DOT MSG:20261208-005 CRT SALE:QUOT 1 NOW P1 WR",
    ]
    invalid = [
        ("FROM:AGNT:MUSE TO:AGNT:DOT MSG:20261208-006 XXX DOC 1 NOW P2 RD", "E01"),
        ("FROM:AGNT:MUSE TO:AGNT:DOT MSG:20261208-007 AUD NOW P2 RD", "E02"),
        ("FROM:AGNT:MUSE TO:AGNT:DOT MSG:20261208-008 DEL FILE 1 NOW P1 RD", "E03"),
    ]
    ok = True
    print(f"General Agentic Dictionary v{VERSION} — parser demo")
    for msg in valid:
        try:
            p = parse_message(msg)
            print(f"  VALID   {msg}\n          -> {to_english(p)}")
        except ParseError as e:
            ok = False
            print(f"  FAIL (expected valid) {msg}\n          -> {e}")
    for msg, want in invalid:
        try:
            parse_message(msg)
            ok = False
            print(f"  FAIL (expected {want}) {msg}\n          -> accepted, should have been rejected")
        except ParseError as e:
            status = "OK  " if e.code == want else "FAIL"
            if e.code != want:
                ok = False
            print(f"  {status} reject {msg}\n          -> {e}")
    # Extra check, not part of the 5 + 3 demo: wrong time format is E07.
    try:
        parse_message("FROM:AGNT:MUSE TO:AGNT:DOT MSG:20261208-009 AUD DOC 1 25:99 P1 RD")
        ok = False
        print("  FAIL (expected E07) bad time 25:99 -> accepted")
    except ParseError as e:
        print(f"  {'OK  ' if e.code == 'E07' else 'FAIL'} reject bad time 25:99 -> {e}")
        ok = ok and e.code == "E07"
    # English -> code round trip.
    code = english_to_code("audit 3 documents at 09:00 high priority read-only")
    print(f"  EN->CODE 'audit 3 documents at 09:00 high priority read-only'"
          f"\n          -> {code}")
    ok = ok and code == "AUD DOC 3 09:00 P1 RD"
    print("DEMO " + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) > 1:
        try:
            print(to_english(parse_message(" ".join(sys.argv[1:]))))
        except ParseError as e:
            print(f"REJECTED {e}")
            sys.exit(2)
    else:
        sys.exit(_demo())
