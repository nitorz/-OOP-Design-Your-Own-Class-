# Base class
class Smartphone:
    def __init__(self, brand, model, battery):
        self.brand = brand
        self.model = model
        self.__battery = battery   # private (encapsulation)

    def call(self, contact):
        print(f"{self.model} calling {contact}...")

    def get_battery(self):
        return f"Battery: {self.__battery}%"

# Child class (inheritance)
class SmartphonePro(Smartphone):
    def __init__(self, brand, model, battery, camera):
        super().__init__(brand, model, battery)
        self.camera = camera

    # Polymorphism (method override)
    def call(self, contact):
        print(f"{self.model} making a video call to {contact} 🎥")

# Objects
phone1 = Smartphone("Samsung", "Galaxy S21", 80)
phone2 = SmartphonePro("Apple", "iPhone 14 Pro", 90, 48)

# Test
phone1.call("Alice")
print(phone1.get_battery())

phone2.call("Bob")
print(phone2.get_battery())