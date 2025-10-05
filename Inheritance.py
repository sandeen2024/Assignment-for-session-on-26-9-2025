# Publications

# Base class
class Publication:
    def __init__(self, name):
        self.name = name

# Subclass for books
class Book(Publication):
    def __init__(self, name, author, page_count):
        super().__init__(name)
        self.author = author
        self.page_count = page_count

    def print_information(self):
        print(f"Book: {self.name}")
        print(f" Author: {self.author}")
        print(f" Pages: {self.page_count}")
        print()

# Subclass for magazines
class Magazine(Publication):
    def __init__(self, name, chief_editor):
        super().__init__(name)
        self.chief_editor = chief_editor

    def print_information(self):
        print(f"Magazine: {self.name}")
        print(f" Chief Editor: {self.chief_editor}")
        print()


# --- Main program for Part 1 ---
donald_duck = Magazine("Donald Duck", "Aki Hyyppä")
compartment_no6 = Book("Compartment No. 6", "Rosa Liksom", 192)

donald_duck.print_information()
compartment_no6.print_information()


# Cars
# Base class
class Car:
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, speed_change):
        self.current_speed += speed_change
        # Ensure the speed stays within valid limits
        if self.current_speed < 0:
            self.current_speed = 0
        elif self.current_speed > self.max_speed:
            self.current_speed = self.max_speed

    def drive(self, hours):
        self.travelled_distance += self.current_speed * hours


# Subclass for electric cars
class ElectricCar(Car):
    def __init__(self, registration_number, max_speed, battery_capacity):
        super().__init__(registration_number, max_speed)
        self.battery_capacity = battery_capacity


# Subclass for gasoline cars
class GasolineCar(Car):
    def __init__(self, registration_number, max_speed, tank_volume):
        super().__init__(registration_number, max_speed)
        self.tank_volume = tank_volume


# --- Main program for Part 2 ---
electric_car = ElectricCar("ABC-15", 180, 52.5)
gasoline_car = GasolineCar("ACD-123", 165, 32.3)

# Set some speeds
electric_car.accelerate(120)
gasoline_car.accelerate(150)

# Drive both cars for 3 hours
electric_car.drive(3)
gasoline_car.drive(3)

# Print results
print(f"Electric car {electric_car.registration_number} has driven {electric_car.travelled_distance} km.")
print(f"Gasoline car {gasoline_car.registration_number} has driven {gasoline_car.travelled_distance} km.")
