
class Distance:
    def __init__(self, km : int | float) -> None:
        self.km = km

    def __str__(self)-> str:
        return f'Distance: {self.km} kilometers.'

    def __repr__(self)-> str:
        return f"Distance(km={self.km})"

    def __add__(self, other : Distance | int | float ) -> Distance:
        value = other.km if isinstance(other, Distance) else other
        return Distance(self.km + value)

    def __iadd__(self, other : Distance | int | float ) -> Distance:
        value = other.km if isinstance(other, Distance) else other
        self.km += value
        return self

    def __mul__(self, other: int | float)-> Distance:
        return Distance(self.km * other)

    def __truediv__(self, other: int | float)-> Distance:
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


# test: __init__ , __repr__
distance = Distance(20)
print(distance)
print(repr(distance))

# test: __add__
distance1 = Distance(20)
distance2 = Distance(30)
distance3 = distance1 + distance2
print(distance3)

# test: __iadd__
distance1 = Distance(20)
distance2 = distance1 + 25
print(distance2)

distance1 = Distance(20)
distance2 = Distance(35)
distance1 += distance2
print(distance1)

# test: __mul__
distance1 = Distance(20)
distance2 = distance1 * 4
print(distance2)

# test: __truediv__
distance1 = Distance(20)
distance2 = distance1 / 7
print(distance2)

# test __lt__, __gt__, __eq__, __le__, __ge__
distance = Distance(50)
print(distance < Distance(60))  # True  # distance.km < 60 == True
print(distance > Distance(120))  # False
print(distance == Distance(100))  # False
print(distance <= Distance(49))  # False
print(distance >= Distance(50)) # True
print(distance)

distance < 60  # True   # distance.km < 60 == True
distance > 120  # False
distance == 100  # False
distance <= 49  # False
distance >= 50  # True