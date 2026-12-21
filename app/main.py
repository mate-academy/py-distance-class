class Distance:
    def __init__(self, km: int | float) -> None:
        self.km = km

    def __str__(self) -> str:
        return f"Distance: {self.km} kilometers."

    def __repr__(self) -> str:
        return f"Distance(km={self.km})"

    def _km(self, other) -> int | float:
        return other.km if isinstance(other, Distance) else other

    def __add__(self, other) -> "Distance":
        return Distance(self.km + self._km(other))

    def __iadd__(self, other) -> "Distance":
        self.km += self._km(other)
        return self

    def __mul__(self, number: int | float) -> "Distance":
        return Distance(self.km * number)

    def __truediv__(self, number: int | float) -> "Distance":
        return Distance(round(self.km / number, 2))

    def __lt__(self, other) -> bool:
        return self.km < self._km(other)

    def __gt__(self, other) -> bool:
        return self.km > self._km(other)

    def __eq__(self, other) -> bool:
        return self.km == self._km(other)

    def __le__(self, other) -> bool:
        return self.km <= self._km(other)

    def __ge__(self, other) -> bool:
        return self.km >= self._km(other)