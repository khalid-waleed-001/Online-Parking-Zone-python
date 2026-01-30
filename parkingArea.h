#ifndef PARKINGAREA_H
#define PARKINGAREA_H

#include "ParkingSlot.h"

class ParkingArea {
private:
    int id;
    int zoneId;
    Vector<ParkingSlot*> slots;
public:
    ParkingArea(int id, int zoneId);
    void addSlot(ParkingSlot* slot);
    ParkingSlot* getSlot(int slotId);
    Vector<ParkingSlot*>& getSlots();
    int getId() const;
    int getZoneId() const;
};

#endif