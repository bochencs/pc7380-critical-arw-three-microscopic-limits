"""Exact finite-degree check of the marked coupling in COUPLING.md.

The two-site graph has six directed jump types, including loops and exits.
The direct calculation follows the original active/sleeper chain.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache

# A cell is -1 for a sleeper, or its nonnegative active count.
SLEEP = (F(1, 3), F(2, 5))
EDGES = (
    ((0, 0, F(1, 4)), (1, 1, F(1, 2)), (2, -1, F(1, 4))),
    ((3, 0, F(1, 3)), (4, 1, F(1, 6)), (5, -1, F(1, 2))),
)
EMPTY = (0,) * 6
MAX_JUMPS = 6


def step(counts, edge):
    return counts[:edge] + (counts[edge] + 1,) + counts[edge + 1:]


def combine(a, b):
    return tuple(x + y for x, y in zip(a, b))


@cache
def direct(state, remaining, taboo=-1):
    active = [i for i in range(2) if state[i] > 0]
    if not active:
        return {(tuple(x == -1 for x in state), EMPTY): F(1)}
    i = active[0]
    result = defaultdict(F)
    sleep = SLEEP[i] if state[i] == 1 else F(0)
    if sleep:
        sleeping = list(state)
        sleeping[i] = -1
        for a, mass in direct(tuple(sleeping), remaining, taboo).items():
            result[a] += sleep * mass
    if not remaining:
        return result
    for edge, j, chance in EDGES[i]:
        if taboo >= 0 and j == taboo:
            continue
        next_state = list(state)
        next_state[i] -= 1
        if j >= 0:
            next_state[j] = abs(next_state[j]) + 1
        for (out, counts), mass in direct(tuple(next_state), remaining - 1, taboo).items():
            result[out, step(counts, edge)] += (1 - sleep) * chance * mass
    return result


def sleep_component(i, law, remaining):
    # Compute s_i E_i D_i from the vacancy part and a taboo jump.
    sleep = defaultdict(F)
    for (out, counts), mass in law.items():
        if not out[i]:
            sleep[out, counts] += SLEEP[i] * mass
            continue
        budget = remaining - sum(counts)
        if not budget:
            continue
        for edge, j, chance in EDGES[i]:
            if j == i:
                continue
            state = [-int(x) for x in out]
            state[i] = 0
            if j >= 0:
                state[j] = abs(state[j]) + 1
            for (other, more), weight in direct(tuple(state), budget - 1, i).items():
                a = (other, step(combine(counts, more), edge))
                sleep[a] -= (1 - SLEEP[i]) * chance * weight * mass
    for a, mass in sleep.items():
        assert 0 <= mass <= SLEEP[i] * law.get(a, 0)
    return sleep


def tagged(i, law, remaining):
    stop = sleep_component(i, law, remaining)
    result = defaultdict(F)
    for (out, counts), mass in stop.items():
        if mass:
            assert not out[i]
            final = list(out)
            final[i] = True
            result[tuple(final), counts] += mass
    if not remaining:
        return result
    onward = {
        a: mass - stop.get(a, 0)
        for a, mass in law.items() if sum(a[1]) < remaining
    }
    for edge, j, chance in EDGES[i]:
        term = onward if j < 0 else tagged(j, onward, remaining - 1)
        for (out, counts), mass in term.items():
            result[out, step(counts, edge)] += chance * mass
    return result


def main():
    runs = 0
    entries = 0
    for total in range(4):
        for n in range(total + 1):
            state = (n, total - n)
            law = direct(state, MAX_JUMPS)
            for i in range(2):
                added = list(state)
                added[i] += 1
                expected = direct(tuple(added), MAX_JUMPS)
                actual = tagged(i, law, MAX_JUMPS)
                assert actual == expected, (state, i)
                runs += 1
                entries += len(expected)
    print(f"{runs} insertions and {entries} marked coefficients matched to degree {MAX_JUMPS}")


if __name__ == "__main__":
    main()

