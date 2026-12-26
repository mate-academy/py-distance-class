class Distance:
    def __init__(self, km: float = 0) -> None:
        self.km = km

    @classmethod
    def from_miles(cls, miles: float):
        return cls(miles * 1.609)

    @staticmethod
    def miles_to_km(miles: float) -> float:
        return miles * 1.609

    @staticmethod
    def km_to_miles(km: float) -> float:
        return km / 1.609
