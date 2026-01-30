from enum import Enum
import time

class RequestStatus(Enum):
    REQUESTED = 1
    ALLOCATED = 2
    OCCUPIED = 3
    RELEASED = 4
    CANCELLED = 5

class ParkingRequest:
    def __init__(self, id: int, vehicle_id: int, requested_zone_id: int):
        self.id = id
        self.vehicle_id = vehicle_id
        self.requested_zone_id = requested_zone_id
        self.status = RequestStatus.REQUESTED
        self.allocated_slot_id = -1  # -1 if none
        self.is_cross_zone = False
        self.start_time = 0.0
        self.end_time = 0.0

    def allocate(self, slot_id: int, cross_zone: bool):
        if self.status != RequestStatus.REQUESTED:
            raise ValueError("Invalid transition")
        self.status = RequestStatus.ALLOCATED
        self.allocated_slot_id = slot_id
        self.is_cross_zone = cross_zone
        self.start_time = time.time()

    def occupy(self):
        if self.status != RequestStatus.ALLOCATED:
            raise ValueError("Invalid transition")
        self.status = RequestStatus.OCCUPIED

    def release(self):
        if self.status != RequestStatus.OCCUPIED:
            raise ValueError("Invalid transition")
        self.status = RequestStatus.RELEASED
        self.end_time = time.time()

    def cancel(self):
        if self.status not in [RequestStatus.REQUESTED, RequestStatus.ALLOCATED]:
            raise ValueError("Invalid transition")
        self.status = RequestStatus.CANCELLED

    def get_status(self) -> RequestStatus:
        return self.status

    def get_id(self) -> int:
        return self.id

    def get_vehicle_id(self) -> int:
        return self.vehicle_id

    def get_requested_zone_id(self) -> int:
        return self.requested_zone_id

    def get_allocated_slot_id(self) -> int:
        return self.allocated_slot_id

    def get_is_cross_zone(self) -> bool:
        return self.is_cross_zone

    def get_duration(self) -> float:
        return self.end_time - self.start_time