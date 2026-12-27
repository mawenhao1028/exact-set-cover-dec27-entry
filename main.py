#!/usr/bin/env python3
"""Exact Set Cover benchmark entry for make.fun.

Reads the single file in /input (named <id>.in) and writes /output/<id>.out
with the same id, creating /output if needed. Falls back to stdin/stdout when
/input holds no file (local testing). Exits 0 on valid input.

Solver: integer bitmasks, empty/duplicate/dominated-subset removal, greedy
upper bound, branch-and-bound over the uncovered element with the fewest
covering subsets, pruned by a disjoint-packing lower bound (max with
ceil(count/max-gain)) and memoization of reached uncovered masks at their
best depth. Python 3 standard library only, no network.
"""

import os
import sys

sys.setrecursionlimit(100000)


def solve_one(U, subsets):
    """Exact minimum number of subsets covering 0..U-1, or -1 if impossible."""
    full = (1 << U) - 1

    # Drop empty subsets and duplicates.
    uniq = list(dict.fromkeys(s for s in subsets if s))

    union = 0
    for m in uniq:
        union |= m
    if union != full:
        return -1
    if U == 0:
        return 0

    # Keep only maximal masks (drop dominated subsets).
    uniq.sort(key=lambda x: x.bit_count(), reverse=True)
    maximal = []
    for m in uniq:
        dominated = False
        for y in maximal:
            if (m | y) == y:
                dominated = True
                break
        if not dominated:
            maximal.append(m)
    masks = maximal
    n = len(masks)

    # For each element, list of subset indices covering it.
    elem_subsets = [[] for _ in range(U)]
    for idx, m in enumerate(masks):
        mm = m
        while mm:
            b = mm & (-mm)
            elem_subsets[b.bit_length() - 1].append(idx)
            mm ^= b

    gain = [m.bit_count() for m in masks]
    max_gain = max(gain)

    # ---- greedy upper bound ---------------------------------------------
    uncovered = full
    chosen = 0
    while uncovered:
        best_i = -1
        best_g = 0
        for i, m in enumerate(masks):
            g = (m & uncovered).bit_count()
            if g > best_g:
                best_g = g
                best_i = i
        uncovered &= ~masks[best_i]
        chosen += 1
    best = chosen

    # ---- branch and bound ------------------------------------------------
    memo = {}  # uncovered mask -> min depth reached

    def branch(uncovered, depth):
        nonlocal best
        if depth >= best:
            return
        if uncovered == 0:
            best = depth
            return
        prev = memo.get(uncovered)
        if prev is not None and prev <= depth:
            return
        if prev is None or depth < prev:
            memo[uncovered] = depth

        cnt = uncovered.bit_count()
        lb = (cnt + max_gain - 1) // max_gain
        if depth + lb >= best:
            return

        # Uncovered element with fewest usable covering subsets.
        best_e = -1
        best_list = None
        mm = uncovered
        while mm:
            b = mm & (-mm)
            e = b.bit_length() - 1
            mm ^= b
            lst = [i for i in elem_subsets[e] if masks[i] & uncovered]
            if best_list is None or len(lst) < len(best_list):
                best_list = lst
                best_e = e
                if len(lst) <= 1:
                    break
        if not best_list:
            return

        # Branch over covering subsets, largest gain first.
        best_list.sort(key=lambda i: gain[i], reverse=True)
        for i in best_list:
            branch(uncovered & ~masks[i], depth + 1)

    branch(full, 0)
    return best


def main():
    input_dir = "/input"
    output_dir = "/output"

    data = None
    input_path = None
    if os.path.isdir(input_dir):
        try:
            files = [f for f in os.listdir(input_dir)
                     if os.path.isfile(os.path.join(input_dir, f))]
        except OSError:
            files = []
        if files:
            input_path = os.path.join(input_dir, files[0])
            with open(input_path, "rb") as f:
                data = f.read()

    if data is None:
        data = sys.stdin.buffer.read()

    # Bulk int parsing (C speed via split + map).
    nums = list(map(int, data.split()))
    pos = 0
    T = nums[pos]
    pos += 1
    out = []
    for _ in range(T):
        U = nums[pos]
        M = nums[pos + 1]
        pos += 2
        subsets = []
        for _ in range(M):
            k = nums[pos]
            pos += 1
            m = 0
            for _ in range(k):
                m |= 1 << nums[pos]
                pos += 1
            subsets.append(m)
        out.append(str(solve_one(U, subsets)))

    result = "\n".join(out) + "\n"
    if input_path is not None:
        os.makedirs(output_dir, exist_ok=True)
        base = os.path.splitext(os.path.basename(input_path))[0]
        with open(os.path.join(output_dir, base + ".out"), "w") as f:
            f.write(result)
    else:
        sys.stdout.write(result)


if __name__ == "__main__":
    main()
