class vehicle:
    def describe(self):
        print("this is a generic vehicle.")
class Car(vehicle):
    print("This is a Bmw m5 cs twinturbo auto transmission alloy wheels 80 degree flat tyres  germany car.")
class Motorcycle(vehicle):
    def decribe(self):
        print("This is a fast motorcycle.")

vehicle = vehicle()
car = Car()
motorcycle = Motorcycle()

