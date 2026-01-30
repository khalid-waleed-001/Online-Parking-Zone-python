from collections import deque
from typing import List
from zone import Zone
from parking_request import ParkingRequest

class AllocationEngine:
    def __init__(self, zones: List[Zone]):
        self.zones = zones
        self.pending_requests: deque[ParkingRequest] = deque()

    def add_request(self, request: ParkingRequest):
        self.pending_requests.append(request)

    def process_allocations(self):
        while self.pending_requests:
            req = self.pending_requests.popleft()
            req_zone = req.get_requested_zone_id()
            allocated = False
            # Same zone first
            for zone in self.zones:
                if zone.get_id() == req_zone:
                    for area in zone.get_areas():
                        for slot in area.get_slots():
                            if slot.is_available():
                                slot.occupy(req.get_vehicle_id())
                                req.allocate(slot.get_id(), False)
                                allocated = True
                                break
                        if allocated:
                            break
                    break
            # Cross-zone if not allocated
            if not allocated:
                for zone in self.zones:
                    for area in zone.get_areas():
                        for slot in area.get_slots():
                            if slot.is_available():
                                slot.occupy(req.get_vehicle_id())
                                req.allocate(slot.get_id(), True)
                                allocated = True
                                break
                        if allocated:
                            break
                    if allocated:
                        break