#ifndef PARKINGREQUEST_H
#define PARKINGREQUEST_H

#include <string>

enum RequestStatus { REQUESTED, ALLOCATED, OCCUPIED, RELEASED, CANCELLED };

class ParkingRequest {
private:
    int id;
    int vehicleId;
    int requestedZoneId;
    RequestStatus status;
    int allocatedSlotId; // -1 if none
    bool isCrossZone;
    long startTime; // Simplified as long
    long endTime;
public:
    ParkingRequest(int id, int vehicleId, int requestedZoneId);
    void allocate(int slotId, bool crossZone);
    void occupy();
    void release();
    void cancel();
    RequestStatus getStatus() const;
    int getId() const;
    int getVehicleId() const;
    int getRequestedZoneId() const;
    int getAllocatedSlotId() const;
    bool getIsCrossZone() const;
    long getDuration() const;
};

#endif