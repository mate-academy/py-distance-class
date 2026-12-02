from __future__ import annotations

from types import NotImplementedType
from typing import Any


class Distance:
    def __init__(self, km: int | float) -> None:
        self.km: int | float = km

    def __str__(self) -> str:
        return f"Distance: {self.km} kilometers."

    def __repr__(self) -> str:
        return f"Distance(km={self.km})"

    @staticmethod
    def _extract_value(other: Any) -> int | float | None:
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

    def __mul__(self, other: int | float) -> Distance | NotImplementedType:
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            return Distance(self.km * other)
        return NotImplemented

    def __truediv__(self, other: int | float) -> Distance | NotImplementedType:
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            if other == 0:
                raise ZeroDivisionError("Cannot divide distance by zero.")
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

    def __eq__(self, other: object) -> bool:
        value = self._extract_value(other)
        if value is None:
            return False
        return self.km == value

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
