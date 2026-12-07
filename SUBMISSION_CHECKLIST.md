# Submission Checklist — Cat's Honest Review v2

## Entry

- Line: `One star. He wakes me at 7 a.m. for 'cuddles', then sleeps through my 3 a.m. performance review.`
- Length: 96 characters (verified programmatically), inside the 1–120 gate.
- Bounty: https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af
- Repo: https://github.com/ahmadsantuy/cats-honest-review
- Owner: ahmadsantuy, referral wsp2r65s

## Why this line

- Cat's voice throughout: a one-star review, a verdict on its human, not a joke about cats in general.
- The twist is a double standard: the human wakes the cat at 7 a.m. for 'cuddles', then sleeps through the cat's 3 a.m. performance review. The setup (7 a.m.) and the turn (3 a.m.) mirror each other.
- Concrete feline details do the work: 7 a.m., 3 a.m., 'cuddles', the performance review — no can-opener or empty-bowl material.
- Tight: two short sentences, 96 characters, nothing wasted.
- Fresh: the cat gives its human a performance review — the review format itself is the joke.

## Checks

- [x] Line is exactly 96 characters (python `len()`, verified).
- [x] `main.py` writes to `os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")` — never a relative path.
- [x] Byte-length size check on the written data.
- [x] Grader-style test: run from a different cwd with `MAKEFUN_OUTPUT_DIR` set — exit 0, two runs byte-identical, no `entry.txt` leaking into the cwd.
- [x] Files world-readable (0644).
- [x] README carries the three live make.fun badges plus a markdown link to make.fun.
- [x] main.py written in one message, revised with a file-tool edit in a separate message.
- [x] Two local commits (initial + revision).
