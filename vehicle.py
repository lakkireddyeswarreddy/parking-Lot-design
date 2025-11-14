
class Vehicle:
    
    def __init__(self, vehicle_number, size, parking_slot_id=None):
        self.__vehicle_number = vehicle_number
        self.__size = size
        self.__parking_slot_id = parking_slot_id
        
    def get_size(self):
        return self.__size
    
    def get_vehicle_number(self):
        return self.__vehicle_number
    
    def get_parking_slot_id(self):
        return self.__parking_slot_id
    
    def set_parking_slot_id(self, slot_id):
        self.__parking_slot_id = slot_id
        
        
        