"""A minimal Nim game solver.

The classic Nim strategy is based on the xor-sum of all heap sizes: a position is
winning for the player to move when the xor is non-zero. A winning move is any
move that changes the heap to a new value so the xor sum becomes zero.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Iterator

__all__ = [
    "Nim",
    "best_move",
    "first_player_wins",
    "is_winning_position",
    "nim_sum",
    "take_stones",
    "winning_move",
    "winner",
    "winner_name",
]


def _validate_heaps(heaps: Iterable[int]) -> tuple[int, ...]:
    normalized = tuple(int(heap) for heap in heaps)
    if any(heap < 0 for heap in normalized):
        raise ValueError("heap sizes cannot be negative")
    return normalized


def nim_sum(heaps: Iterable[int]) -> int:
    """Return the xor total of all heap sizes."""
    total = 0
    for heap in _validate_heaps(heaps):
        total ^= heap
    return total


def is_winning_position(heaps: Iterable[int]) -> bool:
    return nim_sum(heaps) != 0


def first_player_wins(heaps: Iterable[int]) -> bool:
    return is_winning_position(heaps)


def winning_move(heaps: Iterable[int]) -> tuple[int, int] | None:
    """Return the first winning move as (heap_index, stones_taken).

    A winning move is any move that changes the heap to a new value so the xor sum
    becomes zero.
    """
    normalized = _validate_heaps(heaps)
    if not normalized:
        return None

    target = nim_sum(normalized)
    if target == 0:
        return None

    for index, heap in enumerate(normalized):
        if heap == 0:
            continue
        reduced = heap ^ target
        if reduced < heap:
            return index, heap - reduced
    return None


best_move = winning_move


def take_stones(heaps: Iterable[int], heap_index: int, stones: int) -> tuple[int, ...]:
    """Return a new heap tuple after removing stones from a heap."""
    normalized = list(_validate_heaps(heaps))
    if not 0 <= heap_index < len(normalized):
        raise IndexError("heap index out of range")
    if stones <= 0:
        raise ValueError("must take at least one stone")
    if stones > normalized[heap_index]:
        raise ValueError("cannot remove more stones than are in the heap")

    normalized[heap_index] -= stones
    return tuple(normalized)


@dataclass(frozen=True)
class Nim:
    heaps: tuple[int, ...]

    def __init__(self, heaps: Iterable[int] | None = None):
        if heaps is None:
            heaps = ()
        object.__setattr__(self, "heaps", _validate_heaps(heaps))

    @classmethod
    def from_sequence(cls, heaps: Iterable[int]) -> "Nim":
        return cls(heaps)

    @property
    def xor(self) -> int:
        return nim_sum(self.heaps)

    @property
    def is_winning(self) -> bool:
        return self.xor != 0

    def is_winning_position(self) -> bool:
        return self.is_winning

    @property
    def winner_name(self) -> str:
        return "First" if self.is_winning else "Second"

    def legal_moves(self) -> Iterator[tuple[int, int]]:
        for index, heap in enumerate(self.heaps):
            for stones in range(1, heap + 1):
                yield index, stones

    def next_state(self, heap_index: int, stones: int) -> "Nim":
        return Nim(take_stones(self.heaps, heap_index, stones))

    def best_move(self) -> tuple[int, int] | None:
        return winning_move(self.heaps)

    def winner(self) -> bool:
        return self.is_winning

    def first_player_wins(self) -> bool:
        return self.is_winning


def winner(heaps: Iterable[int]) -> bool:
    """Return True if the first player has a winning strategy."""
    return first_player_wins(heaps)


def winner_name(heaps: Iterable[int]) -> str:
    return "First" if winner(heaps) else "Second"


if __name__ == "__main__":
    import sys

    pieces = sys.stdin.read().strip()
    if not pieces:
        print("Second")
    else:
        values = [int(part) for part in pieces.replace(",", " ").split()]
        print(winner_name(values))
