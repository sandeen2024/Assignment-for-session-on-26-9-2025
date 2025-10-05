import random


# 1. Elevator Class

class Elevator:
    def __init__(self, bottom_floor, top_floor):
        self.bottom_floor = bottom_floor
        self.top_floor = top_floor
        self.current_floor = bottom_floor

    def floor_up(self):
        if self.current_floor < self.top_floor:
            self.current_floor += 1
        print(f"Elevator is now on floor {self.current_floor}")

    def floor_down(self):
        if self.current_floor > self.bottom_floor:
            self.current_floor -= 1
        print(f"Elevator is now on floor {self.current_floor}")

    def go_to_floor(self, target_floor):
        print(f"Moving elevator from floor {self.current_floor} to {target_floor}")
        while self.current_floor < target_floor:
            self.floor_up()
        while self.current_floor > target_floor:
            self.floor_down()



# 2. Building Class

class Building:
    def __init__(self, bottom_floor, top_floor, num_elevators):
        self.elevators = [Elevator(bottom_floor, top_floor) for _ in range(num_elevators)]
        self.bottom_floor = bottom_floor
        self.top_floor = top_floor

    def run_elevator(self, elevator_number, destination_floor):
        if 0 <= elevator_number < len(self.elevators):
            print(f"\nRunning Elevator {elevator_number + 1} to floor {destination_floor}:")
            self.elevators[elevator_number].go_to_floor(destination_floor)
        else:
            print("Invalid elevator number!")

    def fire_alarm(self):
        print("\n🚨 FIRE ALARM! All elevators returning to bottom floor!")
        for i, elevator in enumerate(self.elevators):
            print(f"\nElevator {i + 1}:")
            elevator.go_to_floor(self.bottom_floor)



# 3. Car Class (from previous exercise)

class Car:
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, speed_change):
        self.current_speed += speed_change
        if self.current_speed > self.max_speed:
            self.current_speed = self.max_speed
        elif self.current_speed < 0:
            self.current_speed = 0

    def drive(self, hours):
        self.travelled_distance += self.current_speed * hours



# 4. Race Class (Association with Cars)

class Race:
    def __init__(self, name, distance, cars):
        self.name = name
        self.distance = distance
        self.cars = cars

    def hour_passes(self):
        for car in self.cars:
            speed_change = random.randint(-10, 15)
            car.accelerate(speed_change)
            car.drive(1)

    def print_status(self):
        print(f"\n=== Race Status: {self.name} ===")
        print(f"{'Car':<10} {'Max Speed':<12} {'Current Speed':<15} {'Distance':<12}")
        print("-" * 52)
        for car in self.cars:
            print(f"{car.registration_number:<10} {car.max_speed:<12} {car.current_speed:<15} {car.travelled_distance:<12.1f}")

    def race_finished(self):
        return any(car.travelled_distance >= self.distance for car in self.cars)



# MAIN PROGRAM

def main():
    # --- Elevator & Building Demo ---
    print("=== Elevator Simulation ===")
    building = Building(bottom_floor=1, top_floor=10, num_elevators=2)

    # Move elevator 1 up and back down
    building.run_elevator(0, 5)
    building.run_elevator(0, 1)

    # Move elevator 2 to top floor and back
    building.run_elevator(1, 10)
    building.fire_alarm()

    # --- Race Demo ---
    print("\n=== Grand Demolition Derby ===")
    cars = []
    for i in range(1, 11):
        reg = f"ABC-{i}"
        max_speed = random.randint(100, 200)
        cars.append(Car(reg, max_speed))

    race = Race("Grand Demolition Derby", 8000, cars)

    hour = 0
    while not race.race_finished():
        race.hour_passes()
        hour += 1
        if hour % 10 == 0:
            race.print_status()

    print(f"\n🏁 Race finished after {hour} hours!")
    race.print_status()


if __name__ == "__main__":
    main()
