from parking_lot import ParkingLot
from parking_slot import ParkingSlot
from slot_sizes import SlotSizes
from vehicle import Vehicle

if __name__ == "__main__":

    lot = ParkingLot(total_slots=20)

    # Vehicles
    v1 = Vehicle("KA01AB1234", SlotSizes.Small.value)
    v2 = Vehicle("KA01AB9999", SlotSizes.Medium.value)
    v3 = Vehicle("KA01XY2222", SlotSizes.Large.value)
    v4 = Vehicle("KA09TT5555", SlotSizes.Large.value)  

    lot.status()
    
    print("\n--- Parking Vehicles ---")
    print("Parking v1:", lot.park(v1))  
    print("Parking v2:", lot.park(v2))  
    print("Parking v3:", lot.park(v3))
    print("Parking v4:", lot.park(v4))  # This may fail if no large slot left

    print("\n--- Current Status ---")
    
    lot.status()

    print("\n--- Leaving Vehicles ---")
    lot.leave(v2)
    lot.leave(v3)

    print("\n--- Status After Leaving ---")
    lot.status()