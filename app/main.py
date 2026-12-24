from __future__ import annotations
from types import NotImplementedType


class Distance:
    def __init__(self, km: int | float) -> None:
        self.km = km

    def __str__(self) -> str:
        return f"Distance: {self.km} kilometers."

    def __repr__(self) -> str:
        return f"Distance(km={self.km})"

    @staticmethod
    def _extract_value(other: Distance | int | float) -> int | float | None:
        if isinstance(other, Distance):
            return other.km
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            return other
        return None

    def __add__(
            self, other: Distance | int | float
    ) -> Distance | NotImplementedType:
        value = self._extract_value(other)
        if value is None:
            return NotImplemented
        return Distance(self.km + value)

    def __iadd__(
            self, other: Distance | int | float
    ) -> Distance | NotImplementedType:
        value = self._extract_value(other)
        if value is None:
            return NotImplemented
        self.km += value
        return self

    def __mul__(
            self, other: int | float
    ) -> Distance | NotImplementedType:
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            return Distance(self.km * other)
        return NotImplemented

    def __truediv__(
            self, other: int | float
    ) -> Distance | NotImplementedType:
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            return Distance(round(self.km / other, 2))
        return NotImplemented

    def __lt__(
            self, other: Distance | int | float
    ) -> bool | NotImplementedType:
        value = self._extract_value(other)
        if value is None:
            return NotImplemented
        return self.km < value

    def __gt__(
            self, other: Distance | int | float
    ) -> bool | NotImplementedType:
        value = self._extract_value(other)
        if value is None:
            return NotImplemented
        return self.km > value

    def __eq__(
            self, other: object
    ) -> bool | NotImplementedType:
        if isinstance(other, Distance):
            return self.km == other.km
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            return self.km == other
        return NotImplemented

    def __le__(
            self, other: Distance | int | float
    ) -> bool | NotImplementedType:
        value = self._extract_value(other)
        if value is None:
            return NotImplemented
        return self.km <= value

    def __ge__(
            self, other: Distance | int | float
    ) -> bool | NotImplementedType:
        value = self._extract_value(other)
        if value is None:
            return NotImplemented
        return self.km >= value
