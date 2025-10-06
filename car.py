# class Car:
#     def __init__(self, make, model, year):
#         self.make=make
#         self.model=model
#         self.year=year
#         self.odometer_reading=0

#     def get_descritive_name(self):
#         long_name=f'{self.year} {self.make} {self.model}'
#         return long_name.title()
    
#     def read_odometer(self):
#         print(f'this car has {self.odometer_reading} km on it. \n')

#     def update_odometer(self,km):
#         if km > self.odometer_reading:
#             self.odometer_reading = km
#         else:
#             print("you can't roll back an odometer")
    
#     def increment_odometer(self,km):
#         self.odometer_reading += km


# my_new_car = Car("audi", "a4", 2024)
# print(my_new_car.get_descritive_name(), "\n")

# my_new_car.update_odometer(500)
# my_new_car.read_odometer()

# my_new_car.increment_odometer(100)
# my_new_car.read_odometer()

# import time

# print(time.gmtime(0))


import time

class Car:
    def __init__(self, make, model, year):
        self.make=make
        self.model=model
        self.year=year
        self.odometer_reading=0

    def move_car(self,spped):
        start_time = time.time()
        while True:
            if int(time.time() -start_time) ==5:
                self.increment_odometer(10)
                start_time = time.time()
                self.read_odometer()

    def get_descritive_name(self):
        long_name=f'{self.year} {self.make} {self.model}'
        return long_name.title()
    
    def read_odometer(self):
        print(f'this car has {self.odometer_reading} m on it. \n')

    def update_odometer(self,km):
        if km > self.odometer_reading:
            self.odometer_reading = km
        else:
            print("you can't roll back an odometer")
    
    def increment_odometer(self,m):
        self.odometer_reading += m


my_new_car = Car("audi", "a4", 2024)
print(my_new_car.get_descritive_name(), "\n")

my_new_car.move_car(10)
# my_new_car.read_odometer()

# my_new_car.increment_odometer(100)
# my_new_car.read_odometer()


