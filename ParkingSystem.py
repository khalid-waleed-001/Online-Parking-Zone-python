from typing import List
from zone import Zone
from parking_area import ParkingArea
from parking_slot import ParkingSlot
from vehicle import Vehicle
from parking_request import ParkingRequest, RequestStatus
from allocation_engine import AllocationEngine
from rollback_manager import RollbackManager

class ParkingSystem:
    def __init__(self):
        self.zones: List[Zone] = []
        self.vehicles: List[Vehicle] = []
        self.requests: List[ParkingRequest] = []
        self.alloc_engine = AllocationEngine(self.zones)
        self.rollback_mgr = RollbackManager()
        self.next_id = 1

    def add_zone(self, name: str):
        self.zones.append(Zone(self.next_id, name))
        self.next_id += 1

    def add_area(self, zone_id: int, area_id: int):
        for zone in self.zones:
            if zone.get_id() == zone_id:
                zone.add_area(ParkingArea(area_id, zone_id))
                break

    def add_slot(self, zone_id: int, area_id: int, slot_id: int):
        for zone in self.zones:
            if zone.get_id() == zone_id:
                area = zone.get_area(area_id)
                if area:
                    area.add_slot(ParkingSlot(slot_id, zone_id))
                break

    def add_vehicle(self, preferred_zone_id: int):
        self.vehicles.append(Vehicle(self.next_id, preferred_zone_id))
        self.next_id += 1

    def create_request(self, vehicle_id: int, requested_zone_id: int):
        request = ParkingRequest(self.next_id, vehicle_id, requested_zone_id)
        self.requests.append(request)
        self.alloc_engine.add_request(request)
        self.next_id += 1

    def process_requests(self):
        self.alloc_engine.process_allocations()

    def occupy_request(self, request_id: int):
        for req in self.requests:
            if req.get_id() == request_id:
                req.occupy()
                break

    def release_request(self, request_id: int):
        for req in self.requests:
            if req.get_id() == request_id:
                req.release()
                break

    def cancel_request(self, request_id: int):
        for req in self.requests:
            if req.get_id() == request_id:
                req.cancel()
                break

    def rollback(self, k: int):
        self.rollback_mgr.rollback(k)

    def show_analytics(self):
        total_slots = sum(len(area.get_slots()) for zone in self.zones for area in zone.get_areas())
        occupied_slots = sum(1 for zone in self.zones for area in zone.get_areas() for slot in area.get_slots() if not slot.is_available())
        utilization = (occupied_slots / total_slots) * 100 if total_slots > 0 else 0
        completed_requests = [r for r in self.requests if r.get_status() == RequestStatus.RELEASED]
        avg_duration = sum(r.get_duration() for r in completed_requests) / len(completed_requests) if completed_requests else 0
        peak_usage = max((sum(1 for r in self.requests if r.get_status() == RequestStatus.OCCUPIED),), default=0)
        print(f"Zone Utilization: {utilization:.2f}%")
        print(f"Average Duration: {avg_duration:.2f} seconds")
        print(f"Peak Usage: {peak_usage} slots")