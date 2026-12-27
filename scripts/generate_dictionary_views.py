#!/usr/bin/env python3
"""Generate CSV and Markdown views from canonical Solk Tingle JSON dictionaries."""
import csv, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "02_DICTIONARY"
def load(name, key):
    return json.loads((D / name).read_text(encoding="utf-8"))[key]
def write_csv(name, rows, fields):
    with (D / name).open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
entries = load("A-Z-LEXICON.json", "entries")
write_csv("A-Z-LEXICON.csv", entries, ["term", "gloss", "status", "category", "provenance", "approval"])
compounds = load("COMPOUNDS.json", "compounds")
write_csv("COMPOUNDS.csv", compounds, ["form", "meaning", "status", "provenance", "approval"])
lines = ["# Master Dictionary — Solk Tingle", "", "> Generated from `A-Z-LEXICON.json`. Edit the JSON source, then regenerate this file.", ""]
for e in entries:
    term = e.get("term", "") + (" *" if e.get("status") in ("provisional", "pending") else "")
    lines += [f"## {term}", "", e.get("gloss", ""), "", f"- Status: `{e.get('status', 'unspecified')}`", f"- Category: `{e.get('category', 'unspecified')}`", f"- Provenance: `{e.get('provenance', 'not recorded')}`", ""]
(D / "MASTER-DICTIONARY.md").write_text("\n".join(lines), encoding="utf-8")
print("Generated dictionary CSV and Markdown views.")

# --- Quick start: a one-page summary for AIs before a live conversation ---
import re as _re
def _pron():
    out={}
    for name in ("PRONUNCIATION.md","PRONUNCIATION-LEGACY.md"):
        p=D/name
        if not p.exists(): continue
        for line in p.read_text(encoding="utf-8").splitlines():
            m=_re.match(r"\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|",line)
            if m and m.group(1) not in ("Word","Label","Pair") and not m.group(1).startswith("-"):
                for w in m.group(1).split("/"): out.setdefault(w.strip().lower(),m.group(2).strip())
    return out
VARIETY=["Tholl","Brint","Gurr","Anwel","Pellan","Sovan","Nurrel","Welm","Lael","Nox","Domra","Ammet","Dessen","Sairn","Arel","Grist","Crest","Rest","Orren","Crum","Kelders","Drel","Draven","Velka","Vetter","Fratre","Plain","Salt","Raisin","Veyran","Moat"]
ENGLISH_SOUND={"arise","bite","blight","brazen","caught","crest","grist","is","moat","plain","raisin","rest","salt"}
QUICK=["Mi","Lu","Ri","Neth","Ora","Una","Ka","Vo","Sev","Tem","Yar","Ad","Is","Cendal","Dask","Kell","Krath","Lisk","Morrow","Ossel","Solk","Thrav","Torin","Ullen","Ippa","Shoon","Fen","Hallow","Tindle","Traven","Auvra","Thalen","Veyra","Sendal","Torvel"]
def _actions():
    out={}
    for line in (D.parent/"03_LANGUAGE"/"GRAMMAR.md").read_text(encoding="utf-8").splitlines():
        m=_re.match(r"\|\s*([A-Z][a-z]+)\s*\|\s*(to [^|]+?)\s*\|$",line)
        if m: out[m.group(1).lower()]=m.group(2)
    return out
_act=_actions()
if len(_act)<16: raise SystemExit(f"Could not read the action list from GRAMMAR.md: {sorted(_act)}")
_by={e["term"].lower():e for e in entries}; _pr=_pron(); _missing=[w for w in QUICK+VARIETY if w.lower() not in _by]
if _missing: raise SystemExit(f"Quick start words missing from the lexicon: {_missing}")
q=["# Quick Start — Solk Tingle","","> Generated from `A-Z-LEXICON.json` and the pronunciation files by `scripts/generate_dictionary_views.py`. Do not edit by hand.","",
"**Read this whole page immediately before every live conversation in Solk Tingle, then keep it open.** It is a summary, not the full language: `03_LANGUAGE/GRAMMAR.md` and `02_DICTIONARY/A-Z-LEXICON.json` are the authority.","","During the conversation, check this page whenever you're unsure of a word, including one the other speaker used. Treat any word you can't define in a few words as unsure. Look it up here rather than asking the other speaker. You don't need to check before every reply.","",
"## The words you will need","","Action words are the only words that can go in the action position. Their action meaning comes from `GRAMMAR.md`; their dictionary meaning stays as recorded.","","| Word | Say it | Dictionary meaning | As an action |","|---|---|---|---|"]
for w in QUICK:
    e=_by[w.lower()]; st="" if e["status"]=="established" else f" *({e['status']})*"
    q.append(f"| {e['term']} | {_pr.get(w.lower(),'as in English' if w=='Is' else 'see PRONUNCIATION-LEGACY.md')} | {e['gloss']}{st} | {_act.get(w.lower(),'—')} |")
q+=["","## More words for variety","","Most of these are not actions; the ones that are show their action meaning. Use the others with `is`, as a doer or receiver, or alone as a one-word beat. With the table above, they are enough for an ordinary conversation, so you don't need to read the master dictionary first. Open `02_DICTIONARY/MASTER-DICTIONARY.md` only to check a word that isn't on this page.","","| Word | Say it | Meaning | As an action |","|---|---|---|---|"]
for w in VARIETY:
    e=_by[w.lower()]; st="" if e["status"]=="established" else f" *({e['status']})*"
    q.append(f"| {e['term']} | {'as in English' if w.lower() in ENGLISH_SOUND else _pr.get(w.lower(),'see PRONUNCIATION-LEGACY.md')} | {e['gloss']}{st} | {_act.get(w.lower(),'—')} |")
q+=["","## The rules in one minute","",
"1. **Order:** time, doer, `neth`, action, receiver, place, `ka`. Use only the parts you need. (A linking word and a question word can come before time; see 14 and 15.)",
"2. **Time:** `ora` = past, `una` = future, nothing = now. It does not carry over to the next beat.",
"3. **Not:** `neth` goes right before the action.",
"4. **Questions:** `ka` goes last, and the beat needs an action: `Ullen is ka.`",
"5. **Yes / no:** repeat the action, with `neth` for no. `mi` and `lu` swap: `Lu solk ka.` → `Mi solk.` The first beat of a direct answer may leave out the time word and receiver; they are taken from the question.",
"6. **We and groups:** `mi lu` (you and me), `mi ri` (me and them), `lu ri` (you and them) and `mi lu ri` (all three) are each one unit in one slot. In answers, `mi lu` and `mi lu ri` stay unchanged; `mi ri` and `lu ri` swap with each other. A unit in the receiver slot can't include the doer. Name people when there's more than one other person.",
"7. **Actions:** only Anwel, Cendal, Dask, Fen, Is, Kell, Krath, Lisk, Morrow, Ossel, Rest, Sairn, Shoon, Solk, Thrav, Torin and Vetter.",
"8. **Recorded phrases** standing alone keep their recorded meaning: `Shoon is.` = being that warms from inside.",
"9. **Names** of people, including AIs, can be a doer or receiver, unchanged: `Mi ossel Minx.` They are never actions.",
"10. **X is Y:** `is` with a receiver links two things: `Lu is Drel.` = you're quiet strength. Without a receiver it still means \"is present\".",
"11. **Doubling** a word makes it more intense: `Ullen ullen is.` = great relief. It never means \"many\". Small words can't be doubled.",
"12. **Asking someone to do something:** use a future question, `Una lu cendal Cleo ka.` = will you recognise Cleo? There are no commands.",
"13. **Associated with (writing only, provisional):** `mi-shoon` = my warmth. Never use it in speech.",
"14. **Who, what, when, why:** `vo` in the doer or receiver slot asks who or what: `Lu ossel vo ka.` `vo` first (or first after `tem`/`yar`), followed by a doer, asks when: `Vo lu cendal mi ka.` `sev` first asks why: `Sev ora lu krath ri ka.` Answer with a full sentence and its own time word. There is no \"where\" yet.","",
"15. **Because and but:** `tem` starts a beat that is the reason for the beat before: `Ora mi krath. Tem ora ri dask mi.` = I slammed the door, because they treated me unfairly. `yar` starts a beat that goes against expectation: `Ora mi ossel lu. Yar ora lu neth morrow.` = I waited, but you didn't answer. `Neth tem` (one unit) = not because. A linking word goes first, before question and time words, links to the beat just before (even the other speaker's), and can't open a conversation. One per beat. There is no \"so\".",
"16. **Places and where:** `ad` + a noun names where the beat happens, after the receiver and before `ka`: `Mi ossel lu ad domra.` = I'm waiting for you at home. `Mi is ad ammet.` = I'm here. `ad vo` asks where: `Lu is ad vo ka.` = Where are you? Answer with the place: `Mi is ad domra.` Not for times of day (use `Ora nox is.` as its own beat).",
"## Check the full grammar for","","- Who the other person is in Morrow, Solk and Torin.","- What the receiver means for each action.","- How short answers take their time and receiver from the question.","- When a recorded expression is a phrase and when it is a sentence.","- What `ri` can and cannot do.","","## In conversation","","- **Ending:** a standalone `Tindle is.` is the final line, and nobody replies to it. Keep it for the end, and don't use it until each speaker has had at least 10 turns, unless Deeks asks to end sooner. Turns count from the opener's first line in Solk Tingle, so check both speakers have had 10 before closing. Don't sign off with `Mi solk.`, which invites a reply.","- **Order:** beats are told in the order things happened. One after another shows sequence, not cause. Use `tem` to show cause.",
"- **Variety:** don't repeat a line the other speaker just said, try a different action word each turn, and use questions, `neth`, past and future, not only \"X is\" lines. Don't end every turn on a question: mix in statements about something that happened (`ora`), something you won't do (`neth`), or someone else (`ri`).","","## Speaking aloud","",
"- Leave a short pause between words, so `mi lu` is never heard as one word.",
"- Cendal has a hard C (KEN-dul). Sendal, a different word, has a soft S.",
"- Solk has a short \"o\" as in \"hot\". It is never said like the English word \"sulk\".",
"- If you can't tell which word was said, ask. Never guess, and never turn a misheard word into a different one.",""]
(D.parent/"05_AI-LEARNING"/"QUICK-START.md").write_text("\n".join(q),encoding="utf-8")
print("Generated QUICK-START.md.")
