from __future__ import annotations


class Distance:
    def __init__(self, km: int | float) -> None:
        self.km = km

    def __str__(self) -> str:
        return f"Distance: {self.km} kilometers."

    def __repr__(self) -> str:
        return f"Distance(km={self.km})"

    @staticmethod
    def _extract_km(other: object) -> int | float | None:
        if isinstance(other, Distance):
            return other.km
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            return other
        return None

    def __add__(self, other: object) -> "Distance":
        other_km = self._extract_km(other)
        if other_km is None:
            return NotImplemented
        return Distance(self.km + other_km)

    def __iadd__(self, other: object) -> "Distance":
        other_km = self._extract_km(other)
        if other_km is None:
            return NotImplemented
        self.km += other_km
        return self

    def __mul__(self, number: int | float) -> "Distance":
        return Distance(self.km * number)

    def __truediv__(self, number: int | float) -> "Distance":
        return Distance(round(self.km / number, 2))

    def __eq__(self, other: object) -> bool:
        other_km = self._extract_km(other)
        if other_km is None:
            return False
        return self.km == other_km

    def __lt__(self, other: object) -> bool:
        other_km = self._extract_km(other)
        if other_km is None:
            return False
        return self.km < other_km

    def __le__(self, other: object) -> bool:
        other_km = self._extract_km(other)
        if other_km is None:
            return False
        return self.km <= other_km

    def __gt__(self, other: object) -> bool:
        other_km = self._extract_km(other)
        if other_km is None:
            return False
        return self.km > other_km

    def __ge__(self, other: object) -> bool:
        other_km = self._extract_km(other)
        if other_km is None:
            return False
        return self.km >= other_km
