class Vehicle:
    def vehicle_info(self):
        print("Inside vehicle")


class Car(Vehicle):
    def car_info(self):
        print("Inside car")


class SportsCar(Car):
    def sports_car(self):
        print("You are inside Sports car")


sc = SportsCar()


sc.vehicle_info()
sc.car_info()
sc.sports_car()