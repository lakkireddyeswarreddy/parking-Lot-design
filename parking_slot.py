

class ParkingSlot:
    
    def __init__(self, slot_id, slot_size, is_slot_occupied=False):
        self.__slot_id = slot_id
        self.__slot_size = slot_size
        self.__is_slot_occupied = is_slot_occupied
        
    def has_slot_occupied(self):
        return self.__is_slot_occupied
    
    def occupy_slot(self):
        self.__is_slot_occupied = True
        
    def free_slot(self):
        self.__is_slot_occupied = False
        
    def get_slot_id(self):
        return self.__slot_id
    
    def get_slot_size(self):
        return self.__slot_size
    
    def __repr__(self):
        return f"(Slot Id - {self.__slot_id}, : Slot size - {self.__slot_size}, Ocuupied Status : {self.__is_slot_occupied})"