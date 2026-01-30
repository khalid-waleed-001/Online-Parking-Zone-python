#ifndef ROLLBACKMANAGER_H
#define ROLLBACKMANAGER_H

#include "ParkingRequest.h"
#include "ParkingSlot.h"

// Custom stack using linked list
template <typename T>
class Stack {
private:
    struct Node {
        T data;
        Node* next;
        Node(T d) : data(d), next(nullptr) {}
    };
    Node* top;
public:
    Stack() : top(nullptr) {}
    ~Stack() { while (top) { Node* temp = top; top = top->next; delete temp; } }
    void push(T item) {
        Node* newNode = new Node(item);
        newNode->next = top;
        top = newNode;
    }
    T pop() {
        if (!top) throw std::runtime_error("Stack empty");
        T item = top->data;
        Node* temp = top;
        top = top->next;
        delete temp;
        return item;
    }
    bool isEmpty() { return top == nullptr; }
};

struct Operation {
    ParkingRequest* request;
    ParkingSlot* slot;
    bool wasAvailable;
};

class RollbackManager {
private:
    Stack<Operation> operations;
public:
    void recordOperation(ParkingRequest* request, ParkingSlot* slot, bool wasAvailable);
    void rollback(int k);
};

#endif