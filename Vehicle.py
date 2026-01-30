class Vehicle:
    def __init__(self, id: int, preferred_zone_id: int):
        self.id = id
        self.preferred_zone_id = preferred_zone_id

    def get_id(self) -> int:
        return self.id

    def get_preferred_zone_id(self) -> int:
        return self.preferred_zone_id