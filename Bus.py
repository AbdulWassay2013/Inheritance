class vehicle:
    def __init__(self,name,max_speed,mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage
class bus(vehicle):
    pass
obj = bus("School Volvo", 180, 12)
print("Vehicle Name is",obj.name,"Vehicle Max Speed is",obj.max_speed,"Vehicle Mileage is",obj.mileage)