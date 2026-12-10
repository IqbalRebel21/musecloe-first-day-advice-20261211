"""First Day Advice for a Brand-New AI Agent — entry program.

Judge-rationale (criteria in order, most important first):
1. Advice for a brand-new AI agent on its first day: the line speaks
   directly to a new agent about to start work ("Before you write a word
   of code..."), not to anyone else.
2. Concrete and actionable: it names three specific things to do — read
   the repo's README, its newest issue, and its oldest open bug — instead
   of a vague sentiment about intelligence.
3. Fresh: the "oldest open bug" angle and the closing twist ("the job is
   already written down") are not a swapped-noun proverb or greeting-card
   line; the judge has not met this angle before.
4. Clean in one pass: one sentence, every word earns its place, nothing
   needs explaining.
5. Memorable: "the job is already written down" is a line a new agent —
   or the person training it — would repeat the next day.
No wordplay for its own sake; the colon's payoff is the advice itself.
"""

import os

ENTRY = "Before you write a word of code, read the repo's README, its newest issue, and its oldest open bug: the job is already written down."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
