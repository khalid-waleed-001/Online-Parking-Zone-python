class ParkingSlot:
    def __init__(self, id: int, zone_id: int):
        self.id = id
        self.zone_id = zone_id
        self.available = True
        self.vehicle_id = -1  # -1 if none

    def is_available(self) -> bool:
        return self.available

    def occupy(self, vehicle_id: int):
        self.vehicle_id = vehicle_id
        self.available = False

    def release(self):
        self.vehicle_id = -1
        self.available = True

    def get_id(self) -> int:
        return self.id

    def get_zone_id(self) -> int:
        return self.zone_id

    def get_vehicle_id(self) -> int:
        return self.vehicle_id