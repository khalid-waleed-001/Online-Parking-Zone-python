from ParkingSystem import ParkingSystem

def main():
    system = ParkingSystem()
    # Sample setup
    system.add_zone("Downtown")
    system.add_area(1, 1)
    system.add_slot(1, 1, 1)
    system.add_slot(1, 1, 2)
    system.add_vehicle(1)
    system.add_vehicle(1)

    while True:
        print("\n--- Smart Parking System ---")
        print("1. Create Request")
        print("2. Process Requests")
        print("3. Occupy Request")
        print("4. Release Request")
        print("5. Cancel Request")
        print("6. Rollback")
        print("7. Show Analytics")
        print("8. Exit")
        choice = input("Choose: ")
        if choice == "1":
            vid = int(input("Vehicle ID: "))
            zid = int(input("Requested Zone ID: "))
            system.create_request(vid, zid)
        elif choice == "2":
            system.process_requests()
        elif choice == "3":
            rid = int(input("Request ID: "))
            system.occupy_request(rid)
        elif choice == "4":
            rid = int(input("Request ID: "))
            system.release_request(rid)
        elif choice == "5":
            rid = int(input("Request ID: "))
            system.cancel_request(rid)
        elif choice == "6":
            k = int(input("Rollback k: "))
            system.rollback(k)
        elif choice == "7":
            system.show_analytics()
        elif choice == "8":
            break

if __name__ == "__main__":
    main()