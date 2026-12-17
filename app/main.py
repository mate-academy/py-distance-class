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
