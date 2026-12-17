def __lt__(self, other: int | float | Distance) -> bool:
    if isinstance(other, Distance):
        other = other.km

    return self.km < other


def __gt__(self, other: int | float | Distance) -> bool:
    if isinstance(other, Distance):
        other = other.km

    return self.km > other


def __le__(self, other: int | float | Distance) -> bool:
    if isinstance(other, Distance):
        other = other.km

    return self.km <= other


def __ge__(self, other: int | float | Distance) -> bool:
    if isinstance(other, Distance):
        other = other.km

    return self.km >= other


def __eq__(self, other: object) -> bool:
    if isinstance(other, Distance):
        return self.km == other.km

    if isinstance(other, (int, float)):
        return self.km == other

    return False

