from abc import ABC, abstractmethod


class Car(ABC):

    def __init__(self,
                 car_number,
                 full_name,
                 age,
                 team,
                 speed,
                 capacity):

        self.__car_number = car_number
        self.__full_name = full_name
        self.__team = team
        self.__age = age
        self.__speed = speed
        self.__capacity = capacity

    # Getters
    def get_car_number(self):
        return self.__car_number

    def get_full_name(self):
        return self.__full_name

    def get_team(self):
        return self.__team

    def get_age(self):
        return self.__age

    def get_speed(self):
        return self.__speed

    def get_capacity(self):
        return self.__capacity

    # Setters
    def set_full_name(self, full_name):
        if full_name.strip():
            self.__full_name = full_name
        else:
            print("Name cannot be empty.")

    def set_team(self, team):
        if team.strip():
            self.__team = team
        else:
            print("Team cannot be empty.")

    def set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            print("Age must be positive.")

    def set_speed(self, speed):
        if speed > 0:
            self.__speed = speed
        else:
            print("Speed must be positive.")

    def set_capacity(self, capacity):
        if capacity > 0:
            self.__capacity = capacity
        else:
            print("Capacity must be positive.")

    # Abstract Methods
    @abstractmethod
    def performance_score(self):
        pass

    @abstractmethod
    def display_info(self):
        pass