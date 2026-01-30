#ifndef ALLOCATIONENGINE_H
#define ALLOCATIONENGINE_H

#include "ParkingRequest.h"
#include "Zone.h"
#include "Vehicle.h"

// Custom queue using linked list
template <typename T>
class Queue {
private:
    struct Node {
        T data;
        Node* next;
        Node(T d) : data(d), next(nullptr) {}
    };
    Node* front;
    Node* rear;
public:
    Queue() : front(nullptr), rear(nullptr) {}
    ~Queue() { while (front) { Node* temp = front; front = front->next; delete temp; } }
    void enqueue(T item) {
        Node* newNode = new Node(item);
        if (!rear) front = rear = newNode;
        else { rear->next = newNode; rear = newNode; }
    }
    T dequeue() {
        if (!front) throw std::runtime_error("Queue empty");
        T item = front->data;
        Node* temp = front;
        front = front->next;
        if (!front) rear = nullptr;
        delete temp;
        return item;
    }
    bool isEmpty() { return front == nullptr; }
};

class AllocationEngine {
private:
    Vector<Zone*>& zones;
    Queue<ParkingRequest*> pendingRequests;
public:
    AllocationEngine(Vector<Zone*>& zones);
    void addRequest(ParkingRequest* request);
    void processAllocations();
};

#endif