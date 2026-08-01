from garage import Garage
from racer import Racer
from support_vehicle import SupportVehicle


garage = Garage()

print("==================================================")
print("        LIGHTNING MCQUEEN'S GARAGE                ")
print("==================================================\n")


while True:

    print("\n1. Check In")
    print("2. View Garage")
    print("3. Tune Up")
    print("4. Retire")
    print("5. Search")
    print("6. Garage Report")
    print("7. Exit\n")

    choice = input("Enter your choice-> ")

    # Check In
    if choice == "1":

        print("1. Racer")
        print("2. Support Vehicle\n")
        

        vehicle_type = input("Choose Vehicle Type-> ")

        car_number = int(input("Car Number: "))
        full_name = input("Full Name: ")
        age = int(input("Age: "))
        team = input("Team: ")
        speed = float(input("Speed: "))
        capacity = float(input("Capacity: "))

        if vehicle_type == "1":

            races_completed = int(input("Races Completed: "))
            laps_completed = int(input("Laps Completed: "))

            car = Racer(
                car_number,
                full_name,
                age,
                team,
                speed,
                capacity,
                races_completed,
                laps_completed
            )

        elif vehicle_type == "2":

            crew_size = int(input("Crew Size: "))
            reliability = float(input("Reliability: "))

            car = SupportVehicle(
                car_number,
                full_name,
                age,
                team,
                speed,
                capacity,
                crew_size,
                reliability
            )

        else:
            print("Invalid Vehicle Type.")
            continue

        garage.add_car(car)

    # View Garage
    elif choice == "2":

        garage.view_garage()

    # Tune Up
    elif choice == "3":

        car_number = int(input("Enter Car Number: "))

        garage.update_car(car_number)

    # Retire
    elif choice == "4":

        car_number = int(input("Enter Car Number: "))

        garage.retire_car(car_number)

    # Search
    elif choice == "5":

        print("Search By")
        print("1. Car Number")
        print("2. Full Name\n")

        search_choice = input("Choice-> ")

        if search_choice == "1":

            number = int(input("Car Number: "))
            garage.search_car(number)

        elif search_choice == "2":

            name = input("Full Name: ")
            garage.search_car(name)

        else:

            print("Invalid Choice.")

    # Report
    elif choice == "6":

        garage.report()

    # Exit
    elif choice == "7":

        print("Saving Data...")
        garage.save_data()

        print("Goodbye!")
        break

    else:

        print("Invalid Choice.")