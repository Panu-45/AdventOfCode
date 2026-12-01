# AoC 2026 - Day 01 Review

- **Date:** 2026-12-01
- **Files reviewed:** `2026/tasks/day_01.txt`, `2026/input/day_01.csv` (2003 lines, 500 distinct IDs), `2026/solutions/day_01.py`
- **Verification performed:** ran `python3 day_01.py` from `solutions/` (user-approved); independently recomputed frequencies from the raw input with `sort | uniq -c`; hand-traced the task's worked example through the solution's logic.

## Verdict

Both parts are **correct**: Part 1 = 65 837 772 (273 × 812 × 297), Part 2 = 49 776 384 (591 × 128 × 658), confirmed by execution and by an independent recount of the input. The hand-rolled top-3/bottom-3 scan is genuinely correct — including the tricky shift-and-demote cases — which is not easy to get right. However, the solution is ~140 lines of intricate, duplicated logic plus debug output and hardcoded answers to do a job that `collections.Counter` plus `heapq` does in about five lines; the biggest gaps are that the hardcoded answers are not a sustainable check, and the worked example is never actually run through the code.

## Correctness

**Part 1 (three most common IDs, multiplied):** 65837772. ✓ Verified three ways: (1) the script's computed result, (2) the script's hardcoded result, (3) my independent `sort | uniq -c` recount: 297×7, 812×6, 273×6, next best 5. Hand-tracing the example list through the same logic gives 57, 43, 76 → 186276, matching the task.

**Part 2 (three least common IDs, multiplied):** 49776384. ✓ Same three-way verification: 128×1, 591×1, 658×2, next lowest 3. Example trace gives 55, 45, 78 → 193050, matching the task.

**Edge cases examined:**

- **Tie at the 3rd/4th boundary.** "The three most common" is only well-defined if the 3rd and 4th counts differ. Here they do (…6, 6, **5**, 5… and 1, 1, **2**, 3…), so the answer is unique. Ties *inside* the top 3 (812 and 273 both at 6) are harmless because multiplication is commutative. Your code resolves boundary ties by dict iteration order silently — on a different input that could pick the "wrong" one of two equally-common IDs. Since AoC inputs are tie-free by design this is not a bug today, but the assumption is implicit; a one-line `assert` that the 3rd and 4th counts differ would document it.
- **Fewer than three distinct IDs.** The sentinels `(-1, -1)` / `(1000000, 1000000)` would leak into the product (e.g. `int(-1)` as a factor). Unreachable here (500 distinct IDs), but it's the kind of latent edge case a small function + assert would surface.
- **Blank lines.** `row[0]` on an empty CSV row raises `IndexError`. I checked the input: 0 blank lines, all-numeric ASCII, so no risk today — but this is a silent crash waiting for a differently formatted file.
- **Execution:** runs in 0.13 s, no errors. No performance concerns whatsoever.

**No wrong-answer risks for this input.** The verdict on correctness is clean; the issues below are about robustness and structure, not answers.

## What you did well

- **The hand-rolled top-k scan is correct.** The demotion chain (`h3 = h2` only when `h3 < h2`, the `else` branch that still rescues old `h1` into `h3` when `h2 == h1`) maintains the invariant h1 ≥ h2 ≥ h3 through every case I traced, including ties and the sentinel start. Most people's first hand-written top-k has an off-by-one that drops the wrong element; yours doesn't.
- **You verified your answer independently.** Printing the code-computed product next to a manually derived one (`273 * 812 * 297`) is a real verification instinct — and it paid off, they agree. The instinct is right even if the mechanism (hardcoding) needs upgrading.
- **You explored the data before trusting the algorithm.** The sorted count dump and the `num_count > 5` / `< 3` filters are exactly how you'd eyeball whether "top 3" and "bottom 3" are unambiguous. That's good data sense.
- **Consistent shape between the two parts.** Part 2 mirrors Part 1, so if Part 1's logic was right, Part 2 inherited a reviewed structure.

## Issues and improvements

Ordered by impact.

1. **Hardcoded answers are a check that expires.** `calculate_raw = 273 * 812 * 297` compares the algorithm against a snapshot of *this* input's answer. It works today, but it's a manual read-off frozen into code: rerun on any changed input and the script now prints two contradictory "solutions", and nothing catches it. The durable version of the same idea is *cross-validating two independent implementations* — compare your scan's top-3 against `Counter`'s top-3 at runtime. That check is just as strong, survives input changes, and actually tests your hand-rolled logic instead of your arithmetic.
2. **The worked example is never run through the code.** Line 78, `sanity_calc = 76 * 57 * 43`, re-multiplies constants *you already know are right* — it verifies multiplication, not your algorithm. If your scan had a bug, this print would still say 186276. The fix is to embed the example list from the task, pipe it through the same pipeline, and assert 186276 / 193050. This is the single highest-value habit for AoC: every puzzle hands you a free regression test; use it before submitting.
3. **~90 lines of duplicated hand-rolled top-k where stdlib gives you one line.** This is the structural core of the review. Counting (lines 13–19) is `collections.Counter(input_numbers)`. Selecting the top 3 is `counts.most_common(3)`; the bottom 3 is `heapq.nsmallest(3, counts.items(), key=lambda kv: kv[1])`. Why it matters: your version works, but it had to be written twice (mirrored min/max), each copy is ~40 lines of index gymnastics whose correctness is hard to see (I had to trace it case by case), and the next variant — top 5, or tie-broken by ID — means writing it a third time. Hand-rolling it once as a learning exercise is excellent; keeping it as the production path when the stdlib equivalent exists is the suboptimal call. Keep your version around as a scratchpad and cross-check the two (see issue 1).
4. **Debug scaffolding obscures the finished program.** The script prints 500 sorted counts, filtered dumps of rare/common IDs, and intermediate tuples; the actual answers are buried mid-noise. All of that was the right tool *while developing* — it's how you spotted the interesting counts — but a finished solution should read: parse → compute → print two answers. Gate debug output behind a flag or delete it; future-you (and any reviewer) reads top to bottom looking for the answer.
5. **CWD-dependent input path.** `open('../input/day_01.csv')` only works when run *from* `solutions/` — I had to `cd` there to run it; from the repo root it raises `FileNotFoundError`. Anchor the path to the script: `Path(__file__).resolve().parent.parent / "input" / "day_01.csv"`. Then the script runs from anywhere, which also matters when a test harness or a later day's refactor invokes it.
6. **Type inconsistencies in the tracking pairs.** `h1` starts as a `tuple([-1, -1])` but is reassigned as a plain list `[counted_number, num_count]` (lines 29–52). It works because you only index, but the mixed types are a smell that invites a future bug (e.g. the day you compare pairs or put them in a set). Also, IDs stay strings until `int(h1[0])` at multiply time — converting once at parse time (`int(row[0])`) keeps one type end-to-end and fails fast on malformed lines.
7. **Minor craft:** `tuple([-1, -1])` → `(-1, -1)`; `for counted_number in list(individual_counts)` — the `list()` wrapper is unnecessary, iterating a dict yields keys; `"solutions are the same" + str(...)` prints `...sameTrue` (missing separator, and an f-string is clearer); `prevCount`/`newCount` mix camelCase into otherwise snake_case code.

## Algorithm and complexity

**Chosen approach:** one pass over the input to build a frequency map (O(n)), then two linear scans over the d distinct IDs maintaining the best/worst 3 seen so far (O(d) each), plus an O(d log d) sort of all counts for the sanity dump. Total O(n + d log d) time, O(d) space. With n = 2003 and d = 500 this is instantaneous, and it would stay fast up to inputs of several million lines. The approach scales; nothing here would break on Part Two-sized data.

**Alternatives and when they'd win:**

- `Counter(numbers).most_common(k)` — sorts all d distinct counts internally, O(d log d), but the code is one line and obviously correct. The default choice at AoC scale.
- `heapq.nlargest(k, ...)` / `nsmallest(k, ...)` — O(d log k) time, O(k) space. The winner when d is huge and k small (e.g. a million distinct IDs, top 3). This is the scalable generalization of what you hand-rolled: your shift-and-demote scan is exactly a size-3 selection done by hand, and the heap version is the same idea that extends to any k.
- A single fused pass computing both extremes — micro-optimization, irrelevant here; only worth it when the data doesn't fit in memory comfortably.

**Honest assessment:** there is no algorithmic problem to fix on this puzzle — every reasonable approach is equivalent at this size. The differentiator is clarity and bug surface, which is where the stdlib versions win decisively.

## Python craft

- **`collections.Counter`** is the stdlib frequency map — it replaces your entire counting loop, and its `.most_common(k)` replaces the top-k scan:
  ```python
  from collections import Counter
  counts = Counter(numbers)          # numbers already converted to int
  top3_ids, _ = zip(*counts.most_common(3))
  ```
  For the least common, `heapq.nsmallest(3, counts.items(), key=lambda kv: kv[1])` (note `most_common` alone can't do "least" without materializing all of it).
- If you want to keep hand-rolling the count (a fine exercise), the idiomatic middle ground is `counts[k] = counts.get(k, 0) + 1` or `collections.defaultdict(int)` — it removes the four-line if/else without hiding the mechanics.
- **Structure:** wrap the work in `part1(data)` / `part2(data)` functions under `if __name__ == "__main__":`, convert to `int` at parse time, and print one line per part. Functions are also what make the example assertion from issue 2 possible.
- **Paths:** `pathlib.Path(__file__)` anchoring, per issue 5.
- **f-strings** for all the report lines: `print(f"part 1: {p1}")` — shorter than concatenation and no `str()` calls.

## Key takeaways

1. **Check `collections` first when the puzzle says "count things".** Frequency questions on AoC day 1 are almost always a `Counter` away from done; hand-rolled counting and selection are learning exercises, not the final pipeline.
2. **A "sanity check" only counts if it exercises the logic.** Re-multiplying known constants tests nothing; running the task's worked example through your actual pipeline tests everything. Do that before submitting, every day.
3. **Cross-validate implementations, not snapshots.** Comparing two independently written computations stays valid when the input changes; hardcoding an answer doesn't. (You essentially did this by hand — automate it.)
4. **Debug prints are scaffolding, not structure.** Use them liberally while exploring, then strip or gate them so the finished program states its answer in two lines.
5. **Make input assumptions explicit.** "No tie at the 3rd/4th boundary", "at least 3 distinct IDs", "no blank lines" — all true today, all implicit. A one-line `assert` converts each from a silent wrong-answer risk into a loud, documented contract.

## Practice ideas

1. **Rewrite Day 1 in ≤ 15 lines** using `Counter` and `heapq`, confirm it produces 65837772 and 49776384, and diff the experience against today's 140 lines. The point isn't that your version was wrong — it's to calibrate how much stdlib leverage is available.
2. **Add the example regression test:** embed the 21-line example list, run it through your pipeline, and `assert` 186276 and 193050. Then deliberately break your top-3 scan (e.g. drop the `else`-branch rescue of old `h1`) and watch whether the test catches it — that's the moment the habit clicks.
3. **Generalize and stress the edge:** write one `select(counts, k, reverse=False)` that serves both parts, and synthesize a list with a tie exactly at the k-boundary to see the ambiguity for yourself. It teaches why `assert counts[-k-1][1] != counts[-k][1]` is worth writing on future days.
