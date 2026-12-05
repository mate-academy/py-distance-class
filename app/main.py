from __future__ import annotations


class Distance:
    def __init__(self, km: float):
        self.km = km

    def __str__(self) -> str:
        return f"Distance: {self.km} kilometers."

    def __repr__(self) -> str:
        return f"Distance(km={self.km})"

    def __add__(self, other: int | float | Distance) -> Distance:
        value = self._value(other)
        return Distance(round(self.km + value, 12))

    def __iadd__(self, other: int | float | Distance) -> Distance:
        value = self._value(other)
        self.km = round(self.km + value, 12)
        return self

    def __mul__(self, other: int | float) -> Distance:
        if not isinstance(other, (int, float)):
            raise TypeError("Distance can only be multiplied by a number")
        return Distance(round(self.km * other, 12))

    def __truediv__(self, other: int | float) -> Distance:
        if not isinstance(other, (int, float)):
            raise TypeError("Distance can only be divided by a number")
        return Distance(round(self.km / other, 2))

    def _value(self, other: int | float | Distance) -> int | float:
        return other.km if isinstance(other, Distance) else other

    def __lt__(self, other: int | float | Distance) -> bool:
        if not isinstance(other, (int, float, Distance)):
            return NotImplemented
        return self.km < self._value(other)

    def __gt__(self, other: int | float | Distance) -> bool:
        if not isinstance(other, (int, float, Distance)):
            return NotImplemented
        return self.km > self._value(other)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, (int, float, Distance)):
            return False
        return self.km == self._value(other)

    def __le__(self, other: int | float | Distance) -> bool:
        if not isinstance(other, (int, float, Distance)):
            return NotImplemented
        return self.km <= self._value(other)

    def __ge__(self, other: int | float | Distance) -> bool:
        if not isinstance(other, (int, float, Distance)):
            return NotImplemented
        return self.km >= self._value(other)
