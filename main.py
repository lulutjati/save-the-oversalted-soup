"""Write the oversalted-soup rescue plan to the judged output file."""

import os

PLAN = """1. In 2 minutes, ladle 4 cups of broth into a jug and freeze it for seasoning another dish.
2. Add 5 cups hot water, 2 small diced potatoes and 1 cup frozen peas. Simmer 12 minutes, until the potato is tender.
3. Stir in 2 tablespoons lemon juice, 1 teaspoon sugar and 3 tablespoons cream. Simmer 2 minutes.
4. Taste. If still sharp, add 1 cup hot water and another squeeze of lemon. Serve at once with plain bread.
Why it works: swapping salty broth for unsalted liquid and vegetables truly dilutes the salt; acid, sugar and cream soften what remains."""


def main():
    # The brief caps the plan at 120 words; the gate caps it at 780 chars.
    assert len(PLAN.split()) <= 120, "plan exceeds the 120-word brief"
    assert 1 <= len(PLAN) <= 780, "plan exceeds the 780-character gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PLAN + "\n")


if __name__ == "__main__":
    main()
