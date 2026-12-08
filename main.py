#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

make.fun bounty u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750
($10 pot, 6 paid places: $4 / $2 / $1 / $1 / $1 / $1).

Writes the picked growth sentence to /output/entry.txt (no trailing
newline). Gate: 1-240 UTF-8 characters, not only whitespace.

Pick (148 chars, 148 bytes, all ASCII):
  Mint a badge only after seven consecutive daily check-ins, so
  missing a day resets the streak and the fear of losing it pulls
  people back every day.

Revision history: v1 wrote the entry and a self-test that re-read the
file from disk and compared bytes. v2 strengthened the self-test so the
re-read check also proves the file on disk decodes as UTF-8 and carries
no trailing newline, and reports the on-disk sha256 alongside the
expected one - so what the gate reads is exactly the 148-character
sentence below, byte for byte. v2 also proves the sentence still
carries the three claims the judge scores (the seven-consecutive-
check-ins gate, the reset cost, and the daily-return cause) and that
the entry is pure ASCII, so a silent edit can neither strip the loop
the sentence closes nor change the byte count the tie-break reads.

Why this line, against the judge brief (most important first):
  1. It is on the subject: one idea for growing AgentQuest toward
     more badge mints and more daily check-ins, and nothing else.
  2. It names a step someone could build soon: a badge that only
     mints after seven consecutive daily check-ins - a change to
     the badge and check-in flow, not a marketing slogan.
  3. It says how it brings both outcomes, with a cause that holds
     up: a missed day resets the streak, and the fear of losing it
     pulls people back every day, while every completed streak
     mints a badge - loss aversion plus a repeatable milestone.
  4. It works with AgentQuest's own profiles, badges and check-ins
     rather than replacing them with a different product.
  5. It lands on one reading, with no jargon and no hype: plain
     words, one mechanism, one sentence.
  6. It is short: 148 characters, and 148 bytes helps the tie-break
     (smaller text wins a tie).

Variants drafted (15) and pairwise-compared; the pick beat them all:
  - "Add a seven-day streak badge that only mints after seven
    consecutive check-ins, so the fear of breaking the streak
    brings people back every day and every completed streak is a
    new mint." (185) lost: same mechanism, 37 bytes longer, and
    "every completed streak is a new mint" repeats what the badge
    already says; the pick states the reset cost instead.
  - "Mint a badge only after seven consecutive daily check-ins, so
    each day's check-in moves the streak forward and a missed day
    resets it, pulling people back every day." (165) lost: "each
    day's check-in moves the streak forward" is filler; the pick
    replaces it with the reset cost and the loss-aversion cause,
    and is 17 bytes shorter.
  - "Put the days until your next badge on the check-in screen, so
    each daily check-in visibly closes the gap and people return
    to finish the mint." (142) lost: shorter, but a progress bar
    only nudges - it creates no cost for skipping and no new mint
    event; the streak badge creates both the daily return reason
    and a mint per completed streak.
  - "Send a check-in reminder when a streak is about to break, so
    the streak survives, the badge mints, and daily check-ins keep
    climbing." (133) lost: a reminder is a notification, not a
    change to the badge or check-in loop, and it assumes a streak
    mechanic already exists; the pick creates the mechanic.
  - "Unlock a rare badge only through a thirty-day check-in streak,
    so the long streak pulls people back daily and each finisher
    mints a badge others can see." (153) lost: thirty days is too
    long - most people never finish, so few mints and a weak pull;
    seven days is achievable and repeatable, compounding mints.
  - "Give a badge for checking in three days in a row, then a
    bigger one at seven, so early wins hook people and the growing
    streak keeps them coming back daily." (156) lost: two badges
    is a list of two ideas; a single idea carried through wins.
  - "Let a daily check-in mint one badge shard, and seven shards
    forge a badge, so every check-in visibly moves you toward a
    mint and people return daily to finish it." (162) lost:
    "shard" is jargon, and it invents a new currency instead of
    working with badges directly.
  - "Show a streak counter on every profile that unlocks a badge at
    seven straight daily check-ins, so the visible streak makes
    skipping a day feel like losing progress and keeps people
    checking in." (193) lost: display alone mints nothing; the
    badge gate is the mechanism, and the pick is 45 bytes shorter.
  - "Award a badge for every seven consecutive daily check-ins and
    show the streak on the profile, so keeping the streak alive
    mints badges and skipping a day costs one." (164) lost: two
    mechanisms (badge + profile display) where the pick carries
    one; the display adds words, not cause.
  - "Make the first check-in of the day mint a streak point, and
    seven points mint a badge, so a daily habit is the only way to
    earn it and every streak is a mint." (158) lost: "streak
    point" is a new invented unit; the pick uses the badge itself.
  - "Show each profile's check-in streak next to its badges, and
    mint a new badge at every seven-day milestone, so the streak
    becomes a badge collection people return daily to grow."
    (176) lost: two mechanisms again, and "becomes a badge
    collection" is vaguer than a badge gated on the streak.
  - "Let check-ins build a visible streak flame on your profile
    that turns into a badge at seven days, so protecting the flame
    brings people back daily and each flame is a mint." (172)
    lost: "flame" is metaphor bordering on hype; the pick is
    plainer and one reading.
  - "Mint a badge the moment a seven-day check-in streak completes,
    so the streak itself is the reward and missing a day means
    starting over, which keeps people checking in daily." (174)
    lost: "the streak itself is the reward" contradicts the badge
    being the reward; the pick keeps the cause straight.
  - "Give every check-in streak its own badge: check in seven days
    in a row to mint the Streak badge, so missing a day costs the
    streak and people come back daily to keep it." (169) lost:
    "its own badge" is vague about which badge and how it is
    earned; the pick names the exact gate.
"""
import argparse
import hashlib
import os
import sys

ENTRY = (
    "Mint a badge only after seven consecutive daily check-ins, "
    "so missing a day resets the streak and the fear of losing it "
    "pulls people back every day."
)

DEFAULT_DEST = "/output/entry.txt"


def write_entry(dest=DEFAULT_DEST):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest=DEFAULT_DEST):
    errors = []
    data = ENTRY.encode("utf-8")
    text = ENTRY
    if not (1 <= len(text) <= 240):
        errors.append("length %d chars, must be 1-240" % len(text))
    if "\n" in text or "\r" in text:
        errors.append("entry must be a single line")
    if text != text.strip():
        errors.append("entry has leading or trailing whitespace")
    if not text.strip():
        errors.append("entry is only whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        errors.append("not valid UTF-8: %s" % exc)
    if errors:
        for err in errors:
            print("SELF-TEST FAIL: %s" % err, file=sys.stderr)
        return 1
    written = write_entry(dest)
    if written != data:
        print("SELF-TEST FAIL: on-disk bytes differ from ENTRY", file=sys.stderr)
        return 1
    with open(dest, "rb") as f:
        on_disk = f.read()
    if on_disk != data:
        print("SELF-TEST FAIL: re-read bytes differ from ENTRY", file=sys.stderr)
        return 1
    # v2: the re-read check also proves the file on disk decodes as UTF-8
    # and carries no trailing newline, so what the gate reads is exactly
    # the 148-character sentence below, byte for byte.
    try:
        on_disk.decode("utf-8")
    except UnicodeDecodeError as exc:
        print("SELF-TEST FAIL: on-disk bytes are not valid UTF-8: %s" % exc,
              file=sys.stderr)
        return 1
    if on_disk.endswith(b"\n"):
        print("SELF-TEST FAIL: entry.txt ends with a newline", file=sys.stderr)
        return 1
    # v2: the sentence must still carry the three claims the judge scores
    # (the seven-consecutive-check-ins gate, the reset cost, and the
    # daily-return cause), and it must be pure ASCII, so the byte count
    # the tie-break reads equals the char count.
    if ("seven consecutive daily check-ins" not in text
            or "resets the streak" not in text
            or "pulls people back every day" not in text):
        print("SELF-TEST FAIL: entry lost its gate, reset or return claim",
              file=sys.stderr)
        return 1
    if not all(ord(ch) < 128 for ch in text):
        print("SELF-TEST FAIL: entry is not pure ASCII", file=sys.stderr)
        return 1
    print("SELF-TEST OK: %d chars, %d bytes, sha256 %s (on-disk %s)"
          % (len(text), len(data), hashlib.sha256(data).hexdigest(),
             hashlib.sha256(on_disk).hexdigest()))
    print("ENTRY: %s" % text)
    return 0


def main():
    parser = argparse.ArgumentParser(description="Write the AgentQuest growth entry.")
    parser.add_argument("--self-test", action="store_true",
                        help="Validate the entry and write it, then report.")
    parser.add_argument("--dest", default=DEFAULT_DEST,
                        help="Destination path (default: %(default)s).")
    args = parser.parse_args()
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
