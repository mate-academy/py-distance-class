from typing import Union


class Distance:
    def __init__(self, km: Union[int, float]) -> None:
        self.km = km

    def __str__(self) -> str:
        return f"Distance: {self.km} kilometers."

    def __repr__(self) -> str:
        return f"Distance(km={self.km})"

    @staticmethod
    def _get_km(other: object) -> Union[int, float, None]:
        if isinstance(other, Distance):
            return other.km
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            return other
        return None

    def __add__(self, other: Union["Distance", int, float]) -> "Distance":
        other_km = self._get_km(other)
        if other_km is None:
            return NotImplemented
        return Distance(self.km + other_km)

    def __iadd__(self, other: Union["Distance", int, float]) -> "Distance":
        other_km = self._get_km(other)
        if other_km is None:
            return NotImplemented
        self.km += other_km
        return self

    def __mul__(self, other: Union[int, float]) -> "Distance":
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            return Distance(self.km * other)
        return NotImplemented

    def __truediv__(self, other: Union[int, float]) -> "Distance":
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            return Distance(round(self.km / other, 2))
        return NotImplemented

    def __lt__(self, other: Union["Distance", int, float]) -> bool:
        other_km = self._get_km(other)
        if other_km is None:
            return NotImplemented
        return self.km < other_km

    def __gt__(self, other: Union["Distance", int, float]) -> bool:
        other_km = self._get_km(other)
        if other_km is None:
            return NotImplemented
        return self.km > other_km

    def __eq__(self, other: object) -> bool:
        other_km = self._get_km(other)
        if other_km is None:
            return NotImplemented
        return self.km == other_km

    def __le__(self, other: Union["Distance", int, float]) -> bool:
        other_km = self._get_km(other)
        if other_km is None:
            return NotImplemented
        return self.km <= other_km

    def __ge__(self, other: Union["Distance", int, float]) -> bool:
        other_km = self._get_km(other)
        if other_km is None:
            return NotImplemented
        return self.km >= other_km
