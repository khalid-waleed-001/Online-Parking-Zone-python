from collections import deque
from typing import NamedTuple
from parking_request import ParkingRequest
from parking_slot import ParkingSlot

class Operation(NamedTuple):
    request: ParkingRequest
    slot: ParkingSlot
    was_available: bool

class RollbackManager:
    def __init__(self):
        self.operations: deque[Operation] = deque()

    def record_operation(self, request: ParkingRequest, slot: ParkingSlot, was_available: bool):
        self.operations.append(Operation(request, slot, was_available))

    def rollback(self, k: int):
        for _ in range(k):
            if not self.operations:
                break
            op = self.operations.pop()
            if op.was_available:
                op.slot.release()
                op.request.cancel()