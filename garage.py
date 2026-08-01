import json
import os

from racer import Racer
from support_vehicle import SupportVehicle

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json")


class Garage:

    def __init__(self):
        self.cars = {}
        self.load_data()

    # Add Car
    def add_car(self, car):

        if car.get_car_number() in self.cars:
            print("Car Number already exists.")
            return

        self.cars[car.get_car_number()] = car

        self.save_data()

        print("Car Checked In Successfully!")

    # View Garage
    def view_garage(self):

        if len(self.cars) == 0:
            print("Garage is empty.")
            return

        for car in self.cars.values():
            car.display_info()
            print()

    # Search Car
    def search_car(self, value):
        # Search by Car Number
        if isinstance(value, int):

            if value in self.cars:
                self.cars[value].display_info()
            else:
                print("Car not found.")

            return

        # Search by Full Name
        found = False

        for car in self.cars.values():

            if car.get_full_name().lower() == value.lower():
                car.display_info()
                found = True

        if not found:
            print("Car not found.")

    # Retire Car
    def retire_car(self, car_number):

        if car_number not in self.cars:
            print("Car not found.")
            return
 
        car = self.cars[car_number]
        print("You are about to retire this car:")
        car.display_info()
 
        confirm = input("Are you sure? (y/n): ").strip().lower()
 
        if confirm != "y":
            print("Retire cancelled.")
            return
 
        del self.cars[car_number]
 
        self.save_data()
 
        print("Car Retired Successfully!")

    # Update Car
    def update_car(self, car_number):

        if car_number not in self.cars:
            print("Car not found.")
            return

        car = self.cars[car_number]

        name = input("Enter New Name (Leave Empty To Skip): ")
        if name:
            car.set_full_name(name)

        team = input("Enter New Team (Leave Empty To Skip): ")
        if team:
            car.set_team(team)

        age = input("Enter New Age (Leave Empty To Skip): ")
        if age:
            car.set_age(int(age))

        speed = input("Enter New Speed (Leave Empty To Skip): ")
        if speed:
            car.set_speed(float(speed))

        capacity = input("Enter New Capacity (Leave Empty To Skip): ")
        if capacity:
            car.set_capacity(float(capacity))

        if isinstance(car, Racer):

            races = input("Enter New Races Completed (Leave Empty To Skip): ")
            if races:
                car.set_races_completed(int(races))

            laps = input("Enter New Laps Completed (Leave Empty To Skip): ")
            if laps:
                car.set_laps_completed(int(laps))

        elif isinstance(car, SupportVehicle):

            crew = input("Enter New Crew Size (Leave Empty To Skip): ")
            if crew:
                car.set_crew_size(int(crew))

            reliability = input("Enter New Reliability (Leave Empty To Skip): ")
            if reliability:
                car.set_reliability(float(reliability))

        self.save_data()

        print("Car Updated Successfully!")

    # Garage Report
    def report(self):

        if len(self.cars) == 0:
            print("Garage is empty.")
            return

        total_score = 0
        teams = {}

        for car in self.cars.values():

            total_score += car.performance_score()

            team = car.get_team()

            if team not in teams:
                teams[team] = 0

            teams[team] += 1

        print("\n========== Garage Report ==========")
        print("Total Cars:", len(self.cars))
        print("Average Performance:",
              round(total_score / len(self.cars), 2))

        print("\nCars Per Team:")

        for team in teams:
            print(team, ":", teams[team])

    # Save Data
    def save_data(self):

        data = []

        for car in self.cars.values():

            if isinstance(car, Racer):  # isinstance check for Racer

                data.append({
                    "type": "Racer",
                    "car_number": car.get_car_number(),
                    "full_name": car.get_full_name(),
                    "age": car.get_age(),
                    "team": car.get_team(),
                    "speed": car.get_speed(),
                    "capacity": car.get_capacity(),
                    "races_completed": car.get_races_completed(),
                    "laps_completed": car.get_laps_completed()
                })

            elif isinstance(car, SupportVehicle):  # isinstance check for SupportVehicle

                data.append({
                    "type": "SupportVehicle",
                    "car_number": car.get_car_number(),
                    "full_name": car.get_full_name(),
                    "age": car.get_age(),
                    "team": car.get_team(),
                    "speed": car.get_speed(),
                    "capacity": car.get_capacity(),
                    "crew_size": car.get_crew_size(),
                    "reliability": car.get_reliability()
                })

        with open(DATA_FILE, "w") as file:
            json.dump(data, file, indent=4)

    # Load Data
    def load_data(self):

        if not os.path.exists(DATA_FILE):
            return

        with open(DATA_FILE, "r") as file:
            data = json.load(file)

        for item in data:

            if item["type"] == "Racer":

                car = Racer(
                    item["car_number"],
                    item["full_name"],
                    item["age"],
                    item["team"],
                    item["speed"],
                    item["capacity"],
                    item["races_completed"],
                    item["laps_completed"]
                )

            elif item["type"] == "SupportVehicle":

                car = SupportVehicle(
                    item["car_number"],
                    item["full_name"],
                    item["age"],
                    item["team"],
                    item["speed"],
                    item["capacity"],
                    item["crew_size"],
                    item["reliability"]
                )

            self.cars[car.get_car_number()] = car