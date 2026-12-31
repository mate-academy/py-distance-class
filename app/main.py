class Distance:
    def __init__(self, km: int | float) -> None:
        self.km = km

    def __str__(self):
        return f"Distance: {self.km} kilometers."

    def __repr__(self):
        return f"Distance(km={self.km})"

    def _get_value(self, other):
        if isinstance(other, Distance):
            return other.km
        if isinstance(other, (int, float)):
            return other
        return NotImplemented

    def __add__(self, other):
        val = self._get_value(other)
        if val is NotImplemented:
            return NotImplemented
        return Distance(self.km + val)

    def __iadd__(self, other):
        val = self._get_value(other)
        if val is NotImplemented:
            return NotImplemented
        self.km += val
        return self

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            return Distance(self.km * other)
        return NotImplemented

    def __truediv__(self, other):
        if isinstance(other, (int, float)):
            return Distance(round(self.km / other, 2))
        return NotImplemented

    def __lt__(self, other):
        val = self._get_value(other)
        if val is NotImplemented:
            return NotImplemented
        return self.km < val

    def __gt__(self, other):
        val = self._get_value(other)
        if val is NotImplemented:
            return NotImplemented
        return self.km > val

    def __eq__(self, other):
        val = self._get_value(other)
        if val is NotImplemented:
            return NotImplemented
        return self.km == val

    def __le__(self, other):
        val = self._get_value(other)
        if val is NotImplemented:
            return NotImplemented
        return self.km <= val

    def __ge__(self, other):
        val = self._get_value(other)
        if val is NotImplemented:
            return NotImplemented
        return self.km >= val

