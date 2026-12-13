
import mesa
import math


class Appliance(mesa.Agent):

    def __init__(self, model, name, rated_power, power_factor=1.0):

        super().__init__(model)

        self.name = name
        self.rated_power = rated_power
        self.power_factor = power_factor

        # Αρχική κατάσταση συσκευής
        self.is_on = False

        # Αρχικές τιμές ισχύος
        self.active_power = 0.0
        self.reactive_power = 0.0

    def turn_on(self):

        if not self.is_on:
            self.is_on = True
            self.update_power()
            self.model.record_event(self, "ON")

    def turn_off(self):

        if self.is_on:
            self.is_on = False
            self.update_power()
            self.model.record_event(self, "OFF")

    def update_power(self):

        if self.is_on:
            self.active_power = self.rated_power

            # Υπολογισμός άεργου ισχύος από τον συντελεστή ισχύος
            angle = math.acos(self.power_factor)
            self.reactive_power = self.active_power * math.tan(angle)

        else:
            self.active_power = 0.0
            self.reactive_power = 0.0

    def step(self):
        pass
