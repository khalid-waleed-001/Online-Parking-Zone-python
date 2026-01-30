#ifndef VEHICLE_H
#define VEHICLE_H

class Vehicle {
private:
    int id;
    int preferredZoneId;
public:
    Vehicle(int id, int preferredZoneId);
    int getId() const;
    int getPreferredZoneId() const;
};

#endif