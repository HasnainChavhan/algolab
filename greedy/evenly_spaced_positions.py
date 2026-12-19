"""Minimum total movement to place objects at equally spaced integer positions."""
from collections.abc import Sequence


def minimum_movement(positions: Sequence[int], gap: int) -> int:
    """Return minimum sum of absolute movements with nonnegative integer gap.

    Sort the objects: uncrossing any reversed matching cannot increase L1 cost.
    The target for sorted index i is x + i * gap. Its cost is therefore
    abs((position[i] - i * gap) - x). A median of these adjusted positions
    minimizes their sum of absolute deviations.

    Complexity: O(n log n) time, O(n) extra space. Inputs are not mutated.
    """
    if not isinstance(gap, int) or gap < 0:
        raise ValueError("gap must be a nonnegative integer")
    if not positions:
        return 0
    offsets = sorted(value - i * gap for i, value in enumerate(sorted(positions)))
    median = offsets[len(offsets) // 2]
    return sum(abs(value - median) for value in offsets)


def test_minimum_movement():
    assert minimum_movement([], 2) == 0
    assert minimum_movement([6], 9) == 0
    assert minimum_movement([8, 2, 5], 3) == 0
    assert minimum_movement([0, 0, 9], 3) == 6
    assert minimum_movement([-5, -2, 7], 4) == 5
    assert minimum_movement([0, 10, 20], 0) == 20


def test_against_brute_force():
    from itertools import product
    for positions in product(range(-2, 3), repeat=3):
        for gap in range(4):
            expected = min(sum(abs(p - (x + i * gap)) for i, p in enumerate(sorted(positions)))
                           for x in range(-12, 6))
            assert minimum_movement(positions, gap) == expected
