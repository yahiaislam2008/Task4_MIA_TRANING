from car import Car


class SupportVehicle(Car):

    def __init__(self,
                 car_number,
                 full_name,
                 age,
                 team,
                 speed,
                 capacity,
                 crew_size,
                 reliability):

        super().__init__(
            car_number,
            full_name,
            age,
            team,
            speed,
            capacity
        )

        self.set_crew_size(crew_size)
        self.set_reliability(reliability)

    # Getters
    def get_crew_size(self):
        return self.__crew_size

    def get_reliability(self):
        return self.__reliability

    # Setters
    def set_crew_size(self, crew_size):
        if crew_size >= 0:
            self.__crew_size = crew_size
        else:
            raise ValueError("Crew size cannot be negative.")

    def set_reliability(self, reliability):
        if 0 <= reliability <= 100:
            self.__reliability = reliability
        else:
            raise ValueError("Reliability must be between 0 and 100.")

    # Abstract Methods
    def performance_score(self):
        return (self.get_speed() * 5) + (self.get_capacity() * 5)

    def display_info(self):
        print("Car Number: ", self.get_car_number())
        print("Full Name: ", self.get_full_name())
        print("Age: ", self.get_age())
        print("Team: ", self.get_team())
        print("Speed: ", self.get_speed())
        print("Capacity: ", self.get_capacity())
        print("Performance Score: ", self.performance_score())
        print("Crew Size: ", self.get_crew_size())
        print("Reliability: ", self.get_reliability())
