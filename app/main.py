from __future__ import annotations


class Distance:
    def __init__(self, km: int | float) -> None:
        self.km = km

    def __str__(self) -> str:
        return f"Distance: {self.km} kilometers."

    def __repr__(self) -> str:
        return f"Distance(km={self.km})"

    def _get_number_or_km(self, other: object) -> int | float | None:
        if isinstance(other, Distance):
            return other.km
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            return other
        return None

    def __add__(self, other: Distance | int | float) -> Distance:
        amount = self._get_number_or_km(other)
        if amount is None:
            raise TypeError(
                f"Unsupported operand type(s) for +: "
                f"Distance and {type(other).__name__}"
            )
        return Distance(self.km + amount)

    def __iadd__(self, other: Distance | int | float) -> Distance:
        amount = self._get_number_or_km(other)
        if amount is None:
            raise TypeError(
                f"Unsupported operand type(s) for +=: "
                f"Distance and {type(other).__name__}"
            )
        self.km += amount
        return self

    def __mul__(self, other: int | float) -> Distance:
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            return Distance(self.km * other)
        raise TypeError(
            f"Unsupported operand type(s) for *: "
            f"Distance and {type(other).__name__}"
        )

    def __rmul__(self, other: int | float) -> Distance:
        return self.__mul__(other)

    def __truediv__(self, other: int | float) -> Distance:
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            return Distance(round(self.km / other, 2))
        raise TypeError(
            f"Unsupported operand type(s) for /: "
            f"Distance and {type(other).__name__}"
        )

    def __lt__(self, other: Distance | int | float) -> bool:
        amount = self._get_number_or_km(other)
        if amount is None:
            raise TypeError(
                f"Unsupported operand type(s) for <: "
                f"Distance and {type(other).__name__}"
            )
        return self.km < amount

    def __gt__(self, other: Distance | int | float) -> bool:
        amount = self._get_number_or_km(other)
        if amount is None:
            raise TypeError(
                f"Unsupported operand type(s) for >: "
                f"Distance and {type(other).__name__}"
            )
        return self.km > amount

    def __eq__(self, other: Distance | int | float) -> bool:
        amount = self._get_number_or_km(other)
        if amount is None:
            return False
        return self.km == amount

    def __le__(self, other: Distance | int | float) -> bool:
        amount = self._get_number_or_km(other)
        if amount is None:
            raise TypeError(
                f"Unsupported operand type(s) for <=: "
                f"Distance and {type(other).__name__}"
            )
        return self.km <= amount

    def __ge__(self, other: Distance | int | float) -> bool:
        amount = self._get_number_or_km(other)
        if amount is None:
            raise TypeError(
                f"Unsupported operand type(s) for >=: "
                f"Distance and {type(other).__name__}"
            )
        return self.km >= amount
