class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def drive(self):
        print(f"The {self.brand} {self.model} is now driving.")

while True:
    brand_input = input("Enter car brand (or 'exit' to quit): ")
    if brand_input.lower() == 'exit':
        break
    model_input = input("Enter car model: ")

    car = Car(brand_input, model_input)
    car.drive()