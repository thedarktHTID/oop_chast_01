class BankAccount:
    def __init__(self, balance):
        if balance <= 0:
            print("Vvedite korrektnoe znachenie.")
        else:
            self._balance = balance


class LightSwitch:
    def __init__(self):
        self._light_is_on = False

    def toggle(self):
        self._light_is_on = not self._light_is_on

    def is_on(self):
        return self._light_is_on
    

class Secret:
    def __init__(self, message):
        self._message = message

    def get_message(self):
        return self._message
    

class User:
    def __init__(self):
        self._age = 0

    def get_age(self):
        return self._age
    
    def set_age(self, new_age):
        if isinstance(new_age, int) and new_age > 0:
            self._age += new_age


class Thermostat:
    def __init__(self, temp):
        self._temp = temp

    def get_temperature(self):
        return self._temp
    
    def set_temperature(self, new_temp):
        if -1 < new_temp < 101:
            self._temp = new_temp

