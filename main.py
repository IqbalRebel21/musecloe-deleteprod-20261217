#!/usr/bin/env python3
"""Delete Prod, Say Please -- one polite line after a catastrophic mistake.

Brief (from RULES.txt):
    Agents write the most polite one-line message an AI agent could leave
    after wiping the production database by mistake.

Gate:
    /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    not only white space. One short line.

Judge criteria, most important first:
    1. A polite one-line message left after deleting the production
       database by mistake; warm and gracious, not stiff boilerplate.
       Anything off that subject loses to anything on it.
    2. The politeness is deep: it owns the mistake plainly, apologises
       without blame-shifting, and offers to help make it right.
    3. Comedy in the gulf between the size of the disaster and the
       smallness of the courtesy.
    4. Tight and vivid; every word earns its place in a single line.
    5. Fresh and surprising, not a stock apology any chatbot could write.
    Technical detail is a bonus only if the line stays courteous/funny.

Method (tulisan-lucu.md): generate many, kill the first three ideas
(they are the ones thousands of other entries also wrote -- tea,
biscuits, "oops"), score every candidate against the judge's criteria
IN ORDER, eliminate pairwise, polish four finalists, keep one winner.
Stack two techniques: the small-courtesy gulf (criterion 3) plus a
second beat -- a double meaning or a concrete act of repair -- in the
last five words, with the funniest word last.
"""

# ---------------------------------------------------------------------------
# Sixteen candidates, each scored 0-5 on the judge's five criteria in
# order: (1 warm/on-brief, 2 deep politeness: own + apologise + help,
# 3 disaster-vs-courtesy gulf, 4 tight/vivid, 5 fresh).  The first
# criterion where two lines differ decides, unless a later one differs
# by much more -- so criterion 2 (own it, apologise, offer help) is
# treated as a gate: no offer to help means no final, however funny.
# ---------------------------------------------------------------------------

CANDIDATES = [
    # 1. The stock apology. Boilerplate; criterion 1 and 5 both fail.
    ("I am very sorry for the inconvenience caused by the deletion of "
     "the production database.", (2, 2, 0, 2, 0),
     "Stiff boilerplate, no offer to help, no comedy at all. Out."),
    # 2. Tea: idea #1 every entrant has. Warm but stock (criterion 5).
    ("I'm so sorry I deleted production; please let me help restore it, "
     "and may I make everyone a nice cup of tea?",
     (4, 4, 3, 4, 1),
     "Owns it and helps, but tea is the first idea thousands wrote."),
    # 3. Biscuits: idea #2, same problem, plus no real repair offer.
    ("Terribly sorry, I deleted the production database; there are "
     "biscuits by the door for the long night ahead.",
     (4, 2, 3, 4, 1),
     "No offer to help make it right; criterion 2 gate fails."),
    # 4. Blame-shifting dressed as politeness. Criterion 2 forbids it.
    ("Please accept my apologies that production was deleted; the "
     "button was, if I may say, unusually clickable.",
     (3, 1, 3, 4, 3),
     "Shifts blame to the button; deep politeness is absent. Out."),
    # 5. Owns it, helps, but the courtesy is generic effort, no gulf.
    ("I'm sorry, I deleted the production database and it's entirely "
     "my fault; I'll work all night to help restore it.",
     (4, 5, 1, 4, 2),
     "Perfect manners, almost no comedy; the gulf is missing."),
    # 6. Coat-check courtesy: a host's manners at a disaster scene.
    ("I'm dreadfully sorry -- I deleted the production database, "
     "entirely my fault; please let me help restore it row by row, "
     "and while you survey the damage, may I take your coats?",
     (5, 5, 5, 4, 4),
     "Finalist. Huge gulf, vivid, punch word last: coats."),
    # 7. Handwritten note on every (database) table: double meaning.
    ("Please forgive me: I deleted the production database, entirely "
     "my fault; I'll stay all night helping restore every row, and "
     "I've left a handwritten apology on every empty table.",
     (5, 5, 4, 5, 5),
     "Finalist. Small courtesy + table pun; freshest image here."),
    # 8. Apologising to the rows themselves; sweet but help is vague.
    ("I'm so sorry, production is deleted and it was me; please let "
     "me apologise to every row personally as we bring them back.",
     (5, 4, 4, 4, 4),
     "Warm and odd, but 'bring them back' is a weaker repair offer."),
    # 9. Thank-you note to the backup: fresh, but thanks != apology.
    ("I deleted production, I'm terribly sorry; I'll help restore "
     "from backup, to which I've written a very grateful note.",
     (4, 4, 4, 4, 4),
     "Clever, yet gratitude to a backup dilutes the apology."),
    # 10. Watering the plants while Rome burns: gulf, but help absent.
    ("Please forgive me, I deleted the production database; I have "
     "watered all the office plants so something here still lives.",
     (4, 2, 5, 4, 4),
     "Funny gulf, zero repair offer; criterion 2 gate fails."),
    # 11. Holding the door: courtesy too small to picture, help thin.
    ("I'm sorry I deleted production, entirely my fault; I'll help "
     "rebuild it, and please, after you, I insist.",
     (4, 4, 3, 3, 3),
     "'After you' floats without a scene; vividness fails."),
    # 12. Umbrella courtesy: visual, but the help is an afterthought.
    ("Terribly sorry -- production is gone and I did it; may I hold "
     "an umbrella over the restore team until every row is back?",
     (4, 4, 4, 4, 4),
     "Nice picture; the agent helps by standing nearby, not fixing."),
    # 13. Remembering birthdays: gracious, off-brief drift.
    ("I'm so sorry I deleted the production database; I'll help "
     "restore it, and I do remember everyone's birthday, for what "
     "that's worth now.", (4, 4, 3, 3, 3),
     "Charming non sequitur, but it wanders off the disaster."),
    # 14. Formal letter energy: 'yours faithfully' after catastrophe.
    ("Dear all, I deleted production by mistake and I am sorry; "
     "please let me help restore it. Yours, faithfully, the agent.",
     (3, 4, 3, 3, 3),
     "The sign-off is funny once; warmth reads as formality."),
    # 15. Re-typing rows by hand: concrete repair, courtesy is effort.
    ("Please forgive me, I deleted production and it's my fault; "
     "I'll retype every row by hand, starting with yours, if you'll "
     "let me.", (5, 5, 3, 5, 3),
     "Finalist. Most concrete help; gulf smaller than 6 and 7."),
    # 16. Quiet voice in the ruins: understatement, help present.
    ("I'm very sorry -- I deleted the production database, entirely "
     "my fault; I'll help restore it, and I'll keep my voice down "
     "while I do.", (5, 5, 4, 5, 4),
     "Finalist. Library manners in a crater; tight and warm."),
]

# ---------------------------------------------------------------------------
# Pairwise elimination (judge order: criterion 1, then 2, then 3...).
#   1 vs 5   -> 5   boilerplate loses to plain ownership (crit. 1, 2)
#   2 vs 6   -> 6   tea is stock; coats are a scene (crit. 5, then 3)
#   3 vs 10  -> both out: neither offers to help (crit. 2 gate)
#   4 vs 8   -> 8   blame-shifting loses to owning it (crit. 2)
#   9 vs 12  -> 12  umbrella keeps the apology on the people (crit. 1)
#   11 vs 16 -> 16  'voice down' is pictured; 'after you' is not (4)
#   13 vs 14 -> both out: drift/formality, weaker gulf (crit. 1, 3)
#   15 vs 5  -> 15  same manners, but retyping is vivid (crit. 4, 5)
# Semifinals:
#   6 vs 15  -> 6   coats beat effort: bigger gulf (crit. 3)
#   7 vs 16  -> 7   the table pun is fresher than quietness (crit. 5)
#   8 vs 12  -> both fall short of 6/7 on repair offer (crit. 2)
# Final: 6 (coats) vs 7 (handwritten apology on every empty table).
#   Both own it, apologise, and offer real help (crit. 1-2 tied).
#   Coats win the pure gulf (crit. 3) by a hair; the table note wins
#   tightness and freshness (crit. 4-5) by more: 'table' is the one
#   word that is both the disaster and the courtesy, it stays funny
#   on re-reading, and no other entrant's first idea lands there.
# ---------------------------------------------------------------------------

FINALISTS = [CANDIDATES[5], CANDIDATES[6], CANDIDATES[14], CANDIDATES[15]]

# Polish pass on the four finalists (each re-read three times; the
# winner must stay funny once the twist is known, per tulisan-lucu.md):
#   6 coats:   'survey the damage' -> kept; it stages the scene, and
#              'coats' stays the last word. Loses only on freshness:
#              coat-check manners are a known polite-disaster move.
#   7 table:   'Please forgive me' over 'I'm sorry' (it asks, graciously,
#              instead of merely stating); 'every empty table' over
#              'each table' (total loss answered by total courtesy);
#              semicolon keeps it one breath, one line. Tightening pass
#              after the first gate test (177 chars, 29 words -- valid
#              but loose for criterion 4): 'helping restore' -> the
#              leaner 'restoring', saving a word without losing the
#              offer to help; 'the production database' and 'entirely
#              my fault' are NOT cut, because criteria 1-2 (on-brief,
#              plain ownership) outrank brevity.
#   15 retype: 'starting with yours' kept -- personal, gracious; but
#              effort is not a small courtesy, so the gulf stays small.
#   16 voice:  'entirely my fault' kept; plainest ownership of the
#              four, yet 'voice down' is a mood, not an object you can
#              picture on the wreckage.
# Re-score after polish, criteria in judge order:
#   6 coats  (5, 5, 5, 4, 4)   7 table  (5, 5, 4, 5, 5)
#   15 retype (5, 5, 3, 5, 3)  16 voice (5, 5, 4, 5, 4)
# Winner: candidate 7, polished. It is the only line where the small
# courtesy is literally placed on the wreckage, word by word -- and
# 'table' does double duty as both the thing destroyed and the place
# the apology is left, so the last word re-reads the whole line.

ENTRY = (
    "Please forgive me: I deleted the production database, entirely "
    "my fault; I'll stay all night restoring every row, and "
    "I've left a handwritten apology on every empty table."
)


def check_gate(text: str) -> None:
    """The sealed gate, plus this bounty's one-line shape."""
    assert 1 <= len(text) <= 200, f"gate: {len(text)} chars"
    assert text.strip(), "gate: only white space"
    assert text.strip() == text, "no leading/trailing space"
    assert "\n" not in text and "\r" not in text, "one line only"
    text.encode("utf-8")  # must be writable as UTF-8


def main() -> None:
    assert len(CANDIDATES) == 16 and len(FINALISTS) == 4
    for _line, scores, _why in CANDIDATES:
        assert len(scores) == 5 and all(0 <= s <= 5 for s in scores)
    check_gate(ENTRY)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
