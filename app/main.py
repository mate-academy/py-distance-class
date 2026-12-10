class Distance:
    def __init__(self, km: float) -> None:
        self.km = km

    def __add__(self, other: "Distance") -> "Distance":
        if isinstance(other, Distance):
            new_km = self.km + other.km
        else:
            new_km = self.km + other
        return Distance(new_km)

    def __str__(self) -> str:
        return f"Distance: {self.km} kilometers."

    def __repr__(self) -> str:
        return f"Distance(km={self.km})"

    def __iadd__(self, other: float) -> "Distance":
        if isinstance(other, Distance):
            self.km += other.km
        else:
            self.km += other
        return self

    def __mul__(self, other: int) -> "Distance":
        new_km = self.km * other
        return Distance(new_km)

    def __truediv__(self, number: float) -> "Distance":
        new_km = round(self.km / number, 2)
        return Distance(new_km)

    def __lt__(self, other: "Distance") -> bool:
        if isinstance(other, Distance):
            return self.km < other.km
        else:
            return self.km < other

    def __gt__(self, other: "Distance") -> bool:
        if isinstance(other, Distance):
            return self.km > other.km
        else:
            return self.km > other

    def __le__(self, other: "Distance") -> bool:
        if isinstance(other, Distance):
            return self.km <= other.km
        else:
            return self.km <= other

    def __ge__(self, other: "Distance") -> bool:
        if isinstance(other, Distance):
            return self.km >= other.km
        else:
            return self.km >= other

    def __eq__(self, other: "Distance") -> bool:
        if isinstance(other, Distance):
            return self.km == other.km
        else:
            return self.km == other
