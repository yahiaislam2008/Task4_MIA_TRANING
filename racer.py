from car import Car


class Racer(Car):

    def __init__(self,
                 car_number,
                 full_name,
                 age,
                 team,
                 speed,
                 capacity,
                 races_completed,
                 laps_completed):

        super().__init__(
            car_number,
            full_name,
            age,
            team,
            speed,
            capacity
        )

        # i relized that when check in it does not validate the input 
        self.set_races_completed(races_completed)
        self.set_laps_completed(laps_completed)

    # Getters
    def get_races_completed(self):
        return self.__races_completed

    def get_laps_completed(self):
        return self.__laps_completed

    # Setters
    def set_races_completed(self, races_completed):
        if races_completed >= 0:
            self.__races_completed = races_completed
        else:
            raise ValueError("Number of races cannot be negative.")

    def set_laps_completed(self, laps_completed):
        if laps_completed >= 0:
            self.__laps_completed = laps_completed
        else:
            raise ValueError("Number of laps cannot be negative.")

    # Abstract Methods
    def performance_score(self):
        return (self.get_speed() * 10) + self.get_capacity()

    def display_info(self):
        print("Car Number: ", self.get_car_number())
        print("Full Name :", self.get_full_name())
        print("Age :", self.get_age())
        print("Team :", self.get_team())
        print("Speed :", self.get_speed())
        print("Capacity :", self.get_capacity())
        print("Performance Score: ", self.performance_score())
        print("Races Completed: ", self.get_races_completed())
        print("Laps Completed: ", self.get_laps_completed())