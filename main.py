class Car:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price
        self.sold = False

    def sell(self):
        if not self.sold:
            self.sold = True
            print(self.brand, "sotildi")
        else:
            print("Mashina oldin sotilgan")

    def info(self):
        print("Brand:", self.brand)
        print("Narx:", self.price)
        print("Holati:", self.sold)

cars = []

cars.append(Car("BMW", 50000))
cars.append(Car("Mercedes", 65000))
cars.append(Car("Audi", 45000))

for car in cars:
    car.info()

cars[0].sell()
cars[0].sell()

for car in cars:
    print("----------------")
    car.info()
