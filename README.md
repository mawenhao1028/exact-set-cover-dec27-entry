# Exact Set Cover Benchmark (Python)

Tiny, fast exact Set Cover solver for the make.fun bounty. It reads the single
file in `/input` (named `<id>.in`) and writes `/output/<id>.out`, and falls back
to stdin/stdout when `/input` is empty for local testing.

[![make.fun · u-luna-dev-exact-set-cover-benchmark-python-1efc1918](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![rank](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/mawenhao1028/exact-set-cover-dec27-entry/rank.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![reward](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/mawenhao1028/exact-set-cover-dec27-entry/reward.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)

## What it does

Given `T` instances of Set Cover (universe size `U`, `M` subsets), it prints the
exact minimum number of subsets whose union covers every element `0..U-1`, or
`-1` if some element appears in no subset. It is exact — no heuristic answers.

## Approach

Integer bitmasks over the universe, bulk integer parsing, empty/duplicate/
dominated-subset removal (only maximal masks are kept), a greedy upper bound,
and branch-and-bound that branches on the uncovered element with the fewest
remaining covering subsets, prunes with a packing/ceiling lower bound, and
memoizes reached uncovered masks with their best depth. Python 3 standard
library only, no network.

## Run it

```bash
# local testing (stdin -> stdout)
python3 main.py < example.in

# make.fun harness: reads /input/<id>.in, writes /output/<id>.out
python3 main.py
```

No arguments are needed. The program always exits 0 on valid input.

---

Credit: make.fun — referral code `k3mzcbjk`.