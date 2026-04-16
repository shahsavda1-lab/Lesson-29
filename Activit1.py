class Vehicle:
    def __init__(self, name, max_speed, mileage):
        self.name=name
        self.max_speed=max_speed
        self.mileage=mileage

class bus(Vehicle):
    pass

school_bus=bus('school volvo', 195, 12)
print('Vehicle name: ', school_bus.name)
print('Speed: ', school_bus.max_speed)
print('Mileage: ', school_bus.mileage)
