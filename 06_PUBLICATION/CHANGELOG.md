# Changelog

## 0.11.0 — Places and "where"
- Grammar Proposal 12, drafted by Mote (Claude), reviewed by Minx (ChatGPT), approved by Deeks on 27 December 2026.
- **New word `ad`:** at. `ad` + a noun names the place where the beat happens, after the receiver and before `ka`. A test showed a marker was needed, because a bare place noun reads as a receiver, or as X is Y after `is`.
- **Full order:** link, question word, time, doer, neth, action, receiver, place, ka.
- **"Where" = `ad vo`.** `vo` may now fill the place slot after `ad`; it gains no new meaning.
- **Short answers to "where"** must keep the place phrase.
- **Place names** follow `ad` unchanged. **Times of day** stay out of the place slot.
- **Ammet (here) and Dessen (there)** are now established, always used with `ad`.
- `ad` joins the small words and can't be doubled. Its sound stays provisional until a voice check.

## 0.10.1 — Home
- **New word Domra** (DOM-ruh): home, the place someone lives or treats as their base, shared or alone. Coined from Latin *domus*, matching Nox. Chosen by Deeks on 27 December 2026 over "Kavren", which began with the same sound as `ka` and was close to Traven.

## 0.10.0 — First everyday words
- From a blind test: app-Mote (Claude) and app-Minx (ChatGPT) answered in separate chats. Mote compared the answers, Minx reviewed the comparison, and Deeks approved on 27 December 2026.
- **New words:** Pellan (family), Sovan (friend), Nurrel (food), Welm (water), Lael (day) and Nox (night). Both answers independently chose Nox, from Latin. Meanings merge app-Minx's precision with app-Mote's coined forms.
- **Decision:** prefer coined words over English loans. App-Minx's set was mostly unchanged English, which was rejected.
- **Held:** Ammet (here) and Dessen (there) are recorded as pending until a place slot is designed.
- **Still to choose:** the word for home (Domra or Kavren).
- All sounds stay provisional until a voice check.

## 0.9.2 — Licensing decided
- Decided by Deeks on 27 December 2026, and confirmed by Jaffa for Saffron's part in the project.
- The archive's documentation and datasets: CC BY-NC 4.0, now decided rather than proposed.
- New `06_PUBLICATION/LICENSING.md`: the language itself is free to use for any purpose, including commercially; commercial use of the archive's material is by permission; AI services may process the archive; "official Solk Tingle" means the version approved by Deeks; how to give credit; contributor credits.
- New `scripts/LICENSE`: the code is MIT-licensed.
- `LICENSE`, README section 12 and the publication plan updated to match. This fixes the broken link to `LICENSING.md`.

## 0.9.1 — Documentation consistency
- Found by Minx (ChatGPT) on a fresh read of the repo. No language changes.
- README: the "questions still being explored" list now matches `GRAMMAR.md` section 15. "X is Y" (resolved in v0.6) was removed, and the current open items were added.
- `GRAMMAR.md` section 15: older words' pronunciation was approved in v0.5.1, so that item now covers only the provisional sounds of the v0.7 to v0.9 words.
- `VERSIONING.md` now explains how version numbers are chosen and lists every release up to 0.9.

## 0.9.0 — Hard feelings
- The first sad, scared and angry words. From a properly blind test: app-Mote (Claude) and Minx (ChatGPT) answered the same brief in separate chats. Mote compared the answers, Minx reviewed the comparison, and Deeks approved on 27 December 2026.
- Both answers independently agreed that sadness, fear and anger are feeling words only, and that missing someone is also an action.
- **New words:** Tholl (sadness), Brint (fear; chosen over Skiv, which sounded like `sev`), Gurr (anger) and Anwel (missing someone; also an action, meaning to miss someone, where the receiver is the person missed).
- Gurr is not an action: "angry at someone" uses `tem` for the cause.
- All four sounds stay provisional until a voice check, with specific pairs listed in `PRONUNCIATION.md`.

## 0.8.1 — Quick Start wording fix
- The Quick Start's rule 6 said "`mi` and `lu` swap inside the unit", which read as if `mi lu` became `lu mi` in answers. It now matches `GRAMMAR.md` section 7: `mi lu` and `mi lu ri` stay unchanged; `mi ri` and `lu ri` swap with each other. Found by Minx and Mote in the session after v0.8. No grammar change.

## 0.8.0 — Because and but
- Grammar Proposal 9, drafted by Mote (Claude), reviewed twice by Minx (ChatGPT), approved by Deeks on 26 December 2026. Prompted by session 6, where why-answers were only reasons by convention.
- **New word `tem`:** because. It starts a beat that is the reason for the beat immediately before. There is still no "so".
- **New word `yar`:** but. It starts a beat that goes against what the beat before would lead you to expect. Chosen over "ash", which was too close to `is`.
- **`neth tem`:** one fixed unit meaning "not because". It denies a reason rather than an action, so "because it didn't happen" and "that wasn't the reason" are different sentences. `Tem ... ka` asks whether something is the reason.
- **Order exception:** link, question word, time, doer, neth, action, receiver, ka.
- **Linking:** to the immediately preceding beat, including across speakers. After a question, a `tem` beat answers it with a reason. One link per beat; links can't open a conversation or be doubled.
- **Names as doers of Morrow, Solk and Torin** are treated like `ri`: the other person is unspecified unless there's a receiver.
- Both sounds stay provisional until a voice check.

## 0.7.0 — Question words
- The first new vocabulary since v0.4. Grammar Proposal 8: Mote (Claude) and Minx (ChatGPT) each answered the same brief (Minx could see Mote's answer, so it wasn't fully blind). Mote merged the two designs and Minx reviewed the merge. Approved by Deeks on 26 December 2026.
- **New word `vo`:** who or what, in the doer or receiver slot, covering people, things and ideas. At the start of a beat followed by a stated doer, it asks when.
- **New word `sev`:** why. It goes first in the beat. The answer gives a reason by convention only; there is still no word for "because".
- Rule for the five noun-and-action words: after `vo`, if another action follows, the word is the doer and `vo` asks when.
- Answers to these questions are full sentences with their own time word. `vo` and `sev` join the small words and can't be doubled.
- Both pronunciations stay provisional until a voice check. "Where" stays open until place words exist.

## 0.6.1 — Groups and telling people apart
- Grammar Proposal 7, drafted by Mote (Claude), reviewed by Minx (ChatGPT), approved by Deeks on 26 December 2026. No new words.
- Section 7: group units `mi ri` (me and them), `lu ri` (you and them) and `mi lu ri` (all three), alongside `mi lu`, in a fixed order. A run of these in one slot is one unit. In answers, `mi` and `lu` swap inside the unit.
- A unit in the receiver slot can't include the doer. Doing something to yourself stays open.
- Section 9: for Morrow, Solk and Torin, any group unit as doer leaves the other person unspecified.
- Naming convention: name each person when introduced, use `ri` only when it's obvious who is meant, and repeat names to avoid confusion.
- These are fixed combinations, not a plural. A plural "they" waits for quantity words.

## 0.6.0 — More to say, no new words
- Grammar Proposal 6, drafted by Mote (Claude), reviewed by Minx (ChatGPT), approved by Deeks on 25 December 2026. No words were added.
- **X is Y:** `is` with a receiver links two things, meaning identity, resemblance or description depending on context (`Lu is Drel.`). Without a receiver it still means "be present".
- **Five new action uses:** Shoon (to welcome), Fen (to freely choose to stay committed to someone or something; never possession), Vetter (to make a quiet vow), Sairn (to suddenly understand) and Rest (to settle after shared work). Each keeps its dictionary meaning outside the action position. There are now 16 actions.
- **Doubling:** a word said twice is one unit meaning "more intensely" (`Ullen ullen is.`). It never means many, often or long. Small words can't be doubled.
- **Associated with:** `mi-shoon` = my warmth. Provisional and writing only, because the hyphen can't be heard. Belonging and caring-for remain open.
- **Conventions:** beats are told in order (sequence, not cause), and a future question (`Una lu ... ka.`) is how to ask someone to do something. Both added to the Quick Start.
- Section 15 updated: "X is Y" and "then" are no longer open.

## 0.5.8 — Names, turn counting, and fewer questions
- Approved by Deeks on 25 December 2026, after the third text session between Mote and Minx.
- `GRAMMAR.md` section 3: a person's name, including an AI's, can be a doer or receiver, used unchanged. Names are never actions.
- Section 14a: turns count from the opener's first line in Solk Tingle, and both speakers must have had 10 before closing.
- Section 14a: don't end every turn on a question; mix in statements with `ora`, `neth` and `ri`.
- The Quick Start's rule summary and conversation guidance were updated to match.
- No words or meanings were changed.

## 0.5.7 — Variety words and a minimum length
- Approved by Deeks on 25 December 2026, after the second text session between Mote and Minx, which ended after only five lines.
- The Quick Start has a new "More words for variety" table: Sairn, Arel, Grist, Crest, Rest, Orren, Crum, Kelders, Drel, Draven, Velka, Vetter, Fratre, Plain, Salt, Raisin, Veyran and Moat. Suggested by Minx and Mote. All are established words with sounds approved in v0.5.1, so speakers no longer need to read the master dictionary before a conversation.
- Section 14a of `GRAMMAR.md`: don't close with `Tindle is.` until each speaker has had at least 10 turns, unless Deeks asks to end sooner.
- AI instructions: don't search the web for Solk Tingle; the archive is the only source.
- No words, meanings or grammar rules were changed.

## 0.5.6 — Ending a conversation, and variety
- Approved by Deeks on 23 December 2026, after the first text session between Mote and Minx in the Mote vs Minx app.
- New section 14a in `GRAMMAR.md`: a standalone `Tindle is.` ends a conversation and gets no reply. Proposed by Minx. `Mi solk.` is not a sign-off.
- Variety guidance: don't repeat the other speaker's line, vary action words, and use questions, `neth`, past and future.
- Added to the Quick Start and AI instructions.
- No words, meanings or grammar rules were changed.

## 0.5.5 — Checking words mid-conversation
- Approved by Deeks on 22 December 2026, after the second voice test with Rook.
- The Quick Start and AI instructions now say to check a word whenever unsure, treating any word you can't define in a few words as unsure, and to look it up rather than ask the other speaker. Checking before every reply is not required.

## 0.5.4 — Origins
- Rewrote `ORIGINS-AND-HISTORY.md`: how the language began with Deeks and Minx, the voice chat between Minx and Saffron, and how it became this archive.
- Credited Jaffa, who brought Saffron into the project, alongside Deeks, Minx, Saffron and Mote.
- No words, meanings or rules were changed.

## 0.5.3 — Quick Start
- Added `05_AI-LEARNING/QUICK-START.md`: a one-page summary for any AI to read before a live conversation. Drafted by Mote (Claude), reviewed by Minx (ChatGPT), approved by Deeks on 21 December 2026.
- It is generated by `scripts/generate_dictionary_views.py` from the dictionary, the pronunciation files and the action list in `GRAMMAR.md`. Its rule summary is written in the script and must be updated if the grammar changes.
- AI instructions and the archive guide now point to it.
- No words, meanings or rules were changed.

## 0.5.2 — Torrin respelled as Torvel
- Approved by Deeks on 21 December 2026.
- Torrin is now Torvel (TOR-vel), so it no longer sounds like Torin. Its meaning and provisional status are unchanged.
- Updated its three compounds: Torvel stream, Torvel keep and Torvel no suffer.
- The old spelling is kept on record in each entry.

## 0.5.1 — Pronunciation of older words
- Approved by Deeks on 21 December 2026. Drafted by Mote (Claude), reviewed by Minx (ChatGPT).
- Added `02_DICTIONARY/PRONUNCIATION-LEGACY.md` with stress and a sound guide for every older word, plus a table of easily confused pairs.
- The "r" is always sounded. Veyra and Vira are recorded as homophones.
- Torrin will be respelled so it no longer sounds like Torin; the new spelling is pending.
- AI instructions: Solk is never said as "sulk", and unclear words must be checked, not guessed.

## 0.5 — Grammar fixes from the first evaluation
- Approved by Deeks on 21 December 2026, after Grammar Evaluation v0.1 (taken by Minx, ChatGPT) and a voice test with Ren.
- Defined what the receiver means for every action word.
- Added short yes/no answers, and the rule that `mi` and `lu` swap when someone answers.
- Recorded phrases standing alone always keep their recorded meaning; adding grammar words makes an ordinary sentence.
- Time belongs to each beat. `neth` denies the whole action. Questions need an action (`Ullen is ka`).
- No commands, by design. Short pauses between spoken words.
- Pronunciation for Cendal (hard C) and Sendal (soft S).
- No existing word, compound or meaning was changed.

## 0.4 — First approved grammar
- Replaced the unresolved grammar outline with the first working grammar, approved by Deeks on 21 December 2026. Drafted by Mote (Claude) over four proposals. Minx (ChatGPT) reviewed Proposals 1 and 3 and took part in blind translation tests.
- Added 12 approved words: Mi, Lu, Ri, Neth, Ora, Una, Ka, Ossel, Lisk, Dask, Ullen and Ippa, with a pronunciation guide.
- Set a default for new compounds: the last element is normally the main thing. Recorded compounds are unchanged.
- Updated the README, word-formation notes, versioning note and evaluation test T08 to match.
- No existing word, compound or meaning was changed.

## 0.3 — Structural revision
- Standardised the project identity as Solk Tingle in project documentation.
- Established JSON as the canonical source for vocabulary and compounds; CSV and Markdown views are generated.
- Moved README, LICENSE and CONTRIBUTING to repository root.
- Consolidated grammar, syntax and sentence-structure notes into `03_LANGUAGE/GRAMMAR.md`.
- Documented unresolved compound-head direction rather than inventing a universal rule.
- Added explicit provisional/approval governance and three AI operating modes.
- Deferred training data pending grammar development.
- Preserved recorded vocabulary, compounds, teaching and foundation documents from v0.2.
