from __future__ import annotations
# from typing import Union


class Distance:
    # Write your code here
    @staticmethod
    def _get_km(other: Distance | int | float) -> float:
        if isinstance(other, Distance):
            return other.km
        return other

    def __init__(self, km: int | float) -> None:
        self.km = km

    def __str__(self) -> str:
        return f"Distance: {self.km} kilometers."

    def __repr__(self) -> str:
        return f"Distance(km={self.km})"

    def __add__(self, other: Distance | int | float) -> Distance:
        km = self.km + self._get_km(other)
        return Distance(km)

    def __iadd__(self, other: Distance | int | float) -> Distance:
        self.km += self._get_km(other)
        return self

    def __mul__(self, other: Distance | int | float) -> Distance | None:
        if isinstance(other, Distance):
            return None
        km = self.km * other
        return Distance(km)

    def __truediv__(self, other: Distance | int | float) -> Distance | None:
        if isinstance(other, Distance):
            return None
        km = round(self.km / other, 2)
        return Distance(km)

    def __lt__(self, other: "Distance" | int | float) -> bool:
        return self.km < self._get_km(other)

    def __gt__(self, other: "Distance" | int | float) -> bool:
        return self.km > self._get_km(other)

    def __eq__(self, other: "Distance" | int | float) -> bool:
        return self.km == self._get_km(other)

    def __le__(self, other: "Distance" | int | float) -> bool:
        return self.km <= self._get_km(other)

    def __ge__(self, other: "Distance" | int | float) -> bool:
        return self.km >= self._get_km(other)
