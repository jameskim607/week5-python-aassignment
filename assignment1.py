# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"


# Child class (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, battery, storage):
        super().__init__(brand, model)   # Inherit from parent
        self.__battery = battery         # Encapsulation (private attribute)
        self.storage = storage

    def charge(self, amount):
        self.__battery += amount
        if self.__battery > 100:
            self.__battery = 100
        return f"Battery charged to {self.__battery}%"

    def use(self, hours):
        self.__battery -= hours * 10
        if self.__battery < 0:
            self.__battery = 0
        return f"Used phone for {hours}h, battery now {self.__battery}%"

    def get_battery(self):
        return f"Battery: {self.__battery}%"

# Create Smartphone objects
phone1 = Smartphone("Samsung", "Galaxy S23", 80, "256GB")
phone2 = Smartphone("Apple", "iPhone 15", 50, "512GB")

print(phone1.device_info())   # Samsung Galaxy S23
print(phone1.use(3))          # Used phone for 3h, battery now 50%
print(phone1.charge(30))      # Battery charged to 80%
print(phone2.get_battery())   # Battery: 50%
