# Solution for task for py Distance Class

from __future__ import annotations


class Distance:
    def __init__(self, km : int | float) -> None:
        self.km = km

    def __add__(self, other : int | float | Distance) -> Distance:
        if isinstance(other, Distance):  # Other is either object or int
            other = other.km
        result = self.km + other
        return Distance(result)

    def __str__(self) -> str:
        return f"Distance: {self.km} kilometers."

    def __repr__(self) -> str:
        return f"Distance(km={self.km})"

    def __iadd__(self, other : int | float | Distance) -> Distance:
        if isinstance(other, Distance):  # Other is either object or int
            other = other.km
        self.km = self.km + other
        return self

    def __mul__(self, other : int | float) -> Distance:
        result = self.km * other
        return Distance(result)

    def __truediv__(self, other : int | float) -> Distance:
        result = round(self.km / other, 2)
        return Distance(result)

    def __gt__(self, other : int | float | Distance) -> bool:
        if isinstance(other, Distance):  # Other is either object or int
            other = other.km
        return self.km > other

    def __lt__(self, other : int | float | Distance) -> bool:
        if isinstance(other, Distance):  # Other is either object or int
            other = other.km
        return self.km < other

    def __eq__(self, other : int | float | Distance) -> bool:
        if isinstance(other, Distance):  # Other is either object or int
            other = other.km
        return self.km == other

    def __le__(self, other : int | float | Distance) -> bool:
        if isinstance(other, Distance):  # Other is either object or int
            other = other.km
        return self.km <= other

    def __ge__(self, other : int | float | Distance) -> bool:
        if isinstance(other, Distance):  # Other is either object or int
            other = other.km
        return self.km >= other
