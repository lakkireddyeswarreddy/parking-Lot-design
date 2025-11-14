from parking_slot import ParkingSlot
from slot_sizes import SlotSizes
from vehicle import Vehicle
import random

class ParkingLot:
    
    def __init__(self, total_slots):
        self.small_size_slots = list()
        self.medium_size_slots = list()
        self.large_size_slots = list()
        for i in range(total_slots):
            parking_slot = ParkingSlot(i+1, random.choice([slot_size.value for slot_size in SlotSizes]))
            match parking_slot.get_slot_size():
                case SlotSizes.Small.value:
                    self.small_size_slots.append(parking_slot)
                case SlotSizes.Medium.value:
                    self.medium_size_slots.append(parking_slot)
                case SlotSizes.Large.value:
                    self.large_size_slots.append(parking_slot)
        
        self.remaining_small_size_slots = len(self.small_size_slots)
        self.remaining_medium_size_slots = len(self.medium_size_slots)
        self.remaining_large_size_slots = len(self.large_size_slots)
        
    def park(self, vehicle : Vehicle):
        
        match vehicle.get_size():
            case SlotSizes.Small.value:
                if self.remaining_small_size_slots == 0:
                    raise Exception("No small size slots")
                else:
                    while True:
                        parking_slot : ParkingSlot = random.choice(self.small_size_slots)
                        if not parking_slot.has_slot_occupied():
                            parking_slot.occupy_slot()
                            vehicle.set_parking_slot_id(parking_slot.get_slot_id())
                            self.remaining_small_size_slots-=1
                            return parking_slot.get_slot_id()
            case SlotSizes.Medium.value:
                if self.remaining_medium_size_slots == 0:
                    raise Exception("No Medium size slots")
                else:
                    while True:
                        parking_slot : ParkingSlot = random.choice(self.medium_size_slots)
                        if not parking_slot.has_slot_occupied():
                            parking_slot.occupy_slot()
                            vehicle.set_parking_slot_id(parking_slot.get_slot_id())
                            self.remaining_medium_size_slots-=1
                            return parking_slot.get_slot_id()
                        
            case SlotSizes.Large.value:
                if self.remaining_large_size_slots == 0:
                    raise Exception("No Large size slots")
                else:
                    while True:
                        parking_slot : ParkingSlot = random.choice(self.large_size_slots)
                        if not parking_slot.has_slot_occupied():
                            parking_slot.occupy_slot()
                            vehicle.set_parking_slot_id(parking_slot.get_slot_id())
                            self.remaining_large_size_slots-=1
                            return parking_slot.get_slot_id()
                        
                        
    def leave(self, vehicle : Vehicle):
        match vehicle.get_size():
            case SlotSizes.Small.value:
                for slot in self.small_size_slots:
                    if slot.get_slot_id() == vehicle.get_parking_slot_id():
                        slot.free_slot()
                        vehicle.set_parking_slot_id(None)
                        self.remaining_small_size_slots+=1
            case SlotSizes.Medium.value:
                for slot in self.medium_size_slots:
                    if slot.get_slot_id() == vehicle.get_parking_slot_id():
                        slot.free_slot()
                        vehicle.set_parking_slot_id(None)
                        self.remaining_medium_size_slots+=1
                        
            case SlotSizes.Large.value:
                for slot in self.large_size_slots:
                    if slot.get_slot_id() == vehicle.get_parking_slot_id():
                        slot.free_slot()
                        vehicle.set_parking_slot_id(None)
                        self.remaining_large_size_slots+=1
                        
    def status(self):
        
        print(f"Small size slots : {self.small_size_slots}")
        print(f"Medium size slots : {self.medium_size_slots}")
        print(f"Large size slots : {self.large_size_slots}")
        
            
                
            