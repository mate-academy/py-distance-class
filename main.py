
class Distance:
    def __init__(self, km : int):
        self.km = km

    def __str__(self):
        return f'Distance: {self.km} kilometers.'

    def __repr__(self):
        return f"Distance(km={self.km})"

    def __add__(self, other):
        value = other.km if isinstance(other, Distance) else other
        return Distance(self.km + value)

    def __iadd__(self, other):
        value = other.km if isinstance(other, Distance) else other
        self.km += value
        return self

    def __mul__(self, other: int):
        return Distance(self.km * other)

    def __truediv__(self, other: int):
        return Distance(round(self.km / other, 2))

    def __lt__(self, other):
        value = other.km if isinstance(other, Distance) else other
        return self.km < value

    def __gt__(self, other):
        value = other.km if isinstance(other, Distance) else other
        return self.km > value

    def __eq__(self, other):
        value = other.km if isinstance(other, Distance) else other
        return self.km == value

    def __le__(self, other):
        value = other.km if isinstance(other, Distance) else other
        return self.km <= value

    def __ge__(self, other):
        value = other.km if isinstance(other, Distance) else other
        return self.km >= value

