#ifndef PARKINGSYSTEM_H
#define PARKINGSYSTEM_H

#include "Zone.h"
#include "Vehicle.h"
#include "ParkingRequest.h"
#include "AllocationEngine.h"
#include "RollbackManager.h"

class ParkingSystem {
private:
    Vector<Zone*> zones;
    Vector<Vehicle*> vehicles;
    Vector<ParkingRequest*> requests;
    AllocationEngine* allocEngine;
    RollbackManager* rollbackMgr;
    int nextId;
public:
    ParkingSystem();
    ~ParkingSystem();
    void addZone(std::string name);
    void addArea(int zoneId, int areaId);
    void addSlot(int zoneId, int areaId, int slotId);
    void addVehicle(int preferredZoneId);
    void createRequest(int vehicleId, int requestedZoneId);
    void processRequests();
    void occupyRequest(int requestId);
    void releaseRequest(int requestId);
    void cancelRequest(int requestId);
    void rollback(int k);
    void showAnalytics();
};

#endif