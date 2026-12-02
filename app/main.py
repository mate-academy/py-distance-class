from __future__ import annotations


class Distance:
    def __init__(self, km: int | float) -> None:
        self.km = km

    @staticmethod
    def _get_val(value: int | float | Distance) -> int | float:
        if isinstance(value, Distance):
            return value.km
        return value

    def __str__(self) -> str:
        return f"Distance: {self.km} kilometers."

    def __repr__(self) -> str:
        return f"Distance(km={self.km})"

    def __add__(self, second_num: int | float | Distance) -> Distance:
        return Distance(self.km + self._get_val(second_num))

    def __iadd__(self, second_num: int | float | Distance) -> Distance:
        self.km += self._get_val(second_num)
        return self

    def __mul__(self, second_num: int | float) -> Distance:
        if isinstance(second_num, Distance):
            raise TypeError("Accept only numbers")
        return Distance(self.km * second_num)

    def __truediv__(self, second_num: int | float) -> Distance:
        if isinstance(second_num, Distance):
            raise TypeError("Accept only numbers")
        return Distance(round(self.km / second_num, 2))

    def __lt__(self, compare: int | float | Distance) -> bool:
        compare = self._get_val(compare)
        return self.km < compare

    def __gt__(self, compare: int | float | Distance) -> bool:
        compare = self._get_val(compare)
        return self.km > compare

    def __eq__(self, compare: int | float | Distance) -> bool:
        compare = self._get_val(compare)
        return self.km == compare

    def __le__(self, compare: int | float | Distance) -> bool:
        compare = self._get_val(compare)
        return self.km <= compare

    def __ge__(self, compare: int | float | Distance) -> bool:
        compare = self._get_val(compare)
        return self.km >= compare
