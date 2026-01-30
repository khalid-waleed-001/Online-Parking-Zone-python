#ifndef PARKINGSLOT_H
#define PARKINGSLOT_H

class ParkingSlot {
private:
    int id;
    int zoneId;
    bool available;
    int vehicleId; // -1 if none
public:
    ParkingSlot(int id, int zoneId);
    bool isAvailable() const;
    void occupy(int vehicleId);
    void release();
    int getId() const;
    int getZoneId() const;
    int getVehicleId() const;
};

#endif