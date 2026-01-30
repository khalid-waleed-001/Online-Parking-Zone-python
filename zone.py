from typing import List

class ParkingArea:  # Forward declaration placeholder
    pass

class Zone:
    def __init__(self, id: int, name: str):
        self.id = id
        self.name = name
        self.areas: List[ParkingArea] = []

    def add_area(self, area: ParkingArea):
        self.areas.append(area)

    def get_area(self, area_id: int) -> ParkingArea:
        for area in self.areas:
            if area.id == area_id:
                return area
        return None

    def get_areas(self) -> List[ParkingArea]:
        return self.areas

    def get_id(self) -> int:
        return self.id

    def get_name(self) -> str:
        return self.name