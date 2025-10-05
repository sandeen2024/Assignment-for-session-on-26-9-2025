import random

# Step 1: Define the Car class
class Car:
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.current_speed = 0
        self.travelled_distance = 0

    # Step 2: Accelerate method
    def accelerate(self, speed_change):
        self.current_speed += speed_change
        # Ensure speed remains within limits
        if self.current_speed > self.max_speed:
            self.current_speed = self.max_speed
        elif self.current_speed < 0:
            self.current_speed = 0

    # Step 3: Drive method
    def drive(self, hours):
        self.travelled_distance += self.current_speed * hours


# ---------- MAIN PROGRAM ----------

# Step 1 Test: Create a car and print its properties
car1 = Car("ABC-123", 142)
print("Step 1: Initial Car Info")
print(f"Registration Number: {car1.registration_number}")
print(f"Maximum Speed: {car1.max_speed} km/h")
print(f"Current Speed: {car1.current_speed} km/h")
print(f"Travelled Distance: {car1.travelled_distance} km\n")

# Step 2 Test: Accelerate and brake
car1.accelerate(30)
car1.accelerate(70)
car1.accelerate(50)
print("Step 2: After Acceleration")
print(f"Current Speed: {car1.current_speed} km/h")

car1.accelerate(-200)  # Emergency brake
print(f"After Emergency Brake: {car1.current_speed} km/h\n")

# Step 3 Test: Drive the car
car1.accelerate(60)
car1.drive(1.5)
print("Step 3: After Driving")
print(f"Travelled Distance: {car1.travelled_distance} km\n")

# Step 4: Car Race Simulation
cars = []
for i in range(1, 11):
    reg_number = f"ABC-{i}"
    max_speed = random.randint(100, 200)
    cars.append(Car(reg_number, max_speed))

race_finished = False
hour = 0

while not race_finished:
    hour += 1
    for car in cars:
        # Random speed change between -10 and +15 km/h
        change = random.randint(-10, 15)
        car.accelerate(change)
        # Drive for one hour
        car.drive(1)

        # Check if any car has reached 10,000 km
        if car.travelled_distance >= 10000:
            race_finished = True
            break

print(f"Step 4: Race finished in {hour} hours!\n")
print(f"{'Reg. No.':<10} {'Max Speed':<12} {'Current Speed':<15} {'Distance (km)':<15}")
print("-" * 55)
for car in cars:
    print(f"{car.registration_number:<10} {car.max_speed:<12} {car.current_speed:<15} {car.travelled_distance:<15.1f}")
