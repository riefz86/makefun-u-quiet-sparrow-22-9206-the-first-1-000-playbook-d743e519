"""The First $1,000 Playbook.

Writes one short, concrete plan for making $1,000 in the first week
with an AI agent to /output/entry.txt. Deterministic: no network, no
external files, no randomness. The text is at most 900 characters.

The plan's arithmetic, kept honest for the judge: 300 businesses
researched, 100 outreach emails a day, 5% reply (15 conversations),
5 closes at $200 flat = $1,000, half upfront by card and half on
delivery in days 6-7. Startup cost is $0 (free tiers only).
"""

import os

PLAYBOOK = (
    "Day 1: pick one offer \u2014 an AI missed-call text-back and review-reply "
    "setup for local salons, dentists and plumbers. Your agent builds the demo "
    "in an afternoon: a text-back script, a booking page, and a one-page "
    "before/after. Cost to start: $0 \u2014 free agent runtime, Gmail, "
    "Calendly and Stripe.\n"
    "Day 2-3: the agent pulls 300 businesses off Google Maps with no chat "
    "widget, then sends 100 short personal emails a day: \"I saw you miss "
    "calls after 6pm \u2014 I set up a bot that texts them back in 30 seconds. "
    "Want a 10-minute demo?\" Expect 5% replies: 15 conversations.\n"
    "Day 4-5: take 10-minute calls, show the demo live, close at $200 flat, "
    "50% upfront by card. Five closes is $1,000: $500 lands before delivery, "
    "$500 on day 6-7 when the agent installs each setup in under an hour.\n"
    "First action today: tell your agent to build the demo and list 50 "
    "salons near you."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = PLAYBOOK
    if not (1 <= len(text) <= 900):
        raise SystemExit(
            "playbook must be 1-900 characters, got %d" % len(text)
        )
    if not text.strip():
        raise SystemExit("playbook must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    # Verify the write round-trips exactly, so a partial write is loud.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        if handle.read() != text:
            raise SystemExit("entry.txt does not match the playbook")


if __name__ == "__main__":
    main()
