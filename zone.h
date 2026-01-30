#ifndef ZONE_H
#define ZONE_H

#include <string>

// Custom vector for dynamic array
template <typename T>
class Vector {
private:
    T* data;
    int capacity;
    int size;
public:
    Vector() : data(nullptr), capacity(0), size(0) {}
    ~Vector() { delete[] data; }
    void push_back(const T& item) {
        if (size == capacity) {
            capacity = capacity == 0 ? 1 : capacity * 2;
            T* newData = new T[capacity];
            for (int i = 0; i < size; ++i) newData[i] = data[i];
            delete[] data;
            data = newData;
        }
        data[size++] = item;
    }
    T& operator[](int index) { return data[index]; }
    int getSize() const { return size; }
};

class ParkingArea; // Forward declaration

class Zone {
private:
    int id;
    std::string name;
    Vector<ParkingArea*> areas;
public:
    Zone(int id, std::string name);
    void addArea(ParkingArea* area);
    ParkingArea* getArea(int areaId);
    Vector<ParkingArea*>& getAreas();
    int getId() const;
    std::string getName() const;
};

#endif