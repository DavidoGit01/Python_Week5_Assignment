class Smartphone:

## To create attribute and receive values passed in by user  
    def __init__(self,brand,model,price):
        self.brand = brand
        self.model = model
        self.price = price

## To define functions and give instructions (PROGRAM SET UP)
    def call(self,number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def text(self,message):
        print(f"{self.brand} {self.model} sends message: {message}")

class superphone(Smartphone):

    def  face_unlock(self):
        print(f"{self.brand} {self.model} unlocks with face ID")  

Phone1 = Smartphone("Samsung","S22",1200)
phone2 = superphone("Apple", "iphone 15", 2000)

Phone1.call("08163033427")
phone2.text("I Love you")
phone2.face_unlock()