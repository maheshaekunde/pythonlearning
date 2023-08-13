class Car:
    wheel = 4   #class variable
    def __init__(self,company,model,color,milage,price):    #constructor: to intialize class variable without calling method.
        self.company=company    #creating class variable inside constructor
        self.model=model
        self.color=color
        self.milage=milage
        self.price=price

    def start_car(self):
        print("car from company " +self.company+" having model "+self.model+" has started")

    def stop_car(self):
        print("car from company "+self.company+" having model "+self.model+" has stopped")

    def car_details(self):
        print("comapany of the car is "+self.company)
        print("model of the car is "+self.model)
        print("Color of the car is "+self.color)
        print("Milage of the car is "+str(self.milage))
        print("Price of the car is "+str(self.price))
        print("Numbers of wheels in car "+str(Car.wheel))
        print("---------------------------------------------")


obj_car=Car("BMW","X series","White",15,4000000)

obj_car.start_car()
obj_car.stop_car()
obj_car.car_details()

obj_car2=Car("Honda","amaze","black",14,250000)
obj_car2.start_car()
obj_car2.stop_car()
obj_car.car_details()