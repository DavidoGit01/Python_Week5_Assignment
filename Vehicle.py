class Vehicle:

##Default Method
    def move(self):
        pass
##Create Setup
class Car(Vehicle):
    def move(self):
        print("Driving")

class Airplane(Vehicle):
    def move(self):
        print("Flying")

class Boat(Vehicle):
    def move(self):
        print("Sailing")

## To create object to receive input we put them in an array
vehicles = [Car(),Airplane(),Boat()]

## To use the object to peform an instruction
for v in vehicles:
    v.move()

