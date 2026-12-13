
from appliances.base_appliance import Appliance


class AirConditioner(Appliance):

    def __init__(self, model):

        # Βασικά χαρακτηριστικά κλιματιστικού
        super().__init__(
            model,
            name="Air Conditioner",
            rated_power=1200,
            power_factor=0.90
        )

        # Θερμικές παράμετροι δωματίου
        self.room_temperature = 28.0
        self.ambient_temperature = 30.0

        self.thermal_resistance = 0.01
        self.thermal_capacitance = 500000.0

        # Συντελεστής ψύξης
        self.cooling_rate = 0.0015

        # Όρια θερμοστάτη
        self.upper_limit = 26.0
        self.lower_limit = 24.0

    def step(self):

        # Λήψη εξωτερικής θερμοκρασίας
        self.ambient_temperature = self.model.outdoor_temperature

        dt = 60  # Ένα λεπτό σε seconds

        # Θερμική μεταβολή λόγω εξωτερικού περιβάλλοντος
        thermal_change = (
            (self.ambient_temperature - self.room_temperature)
            / (self.thermal_resistance * self.thermal_capacitance)
        )

        # Ψύξη από το κλιματιστικό
        cooling_effect = self.cooling_rate if self.is_on else 0.0

        # Ενημέρωση θερμοκρασίας δωματίου
        self.room_temperature += (
            thermal_change - cooling_effect
        ) * dt

        # Έλεγχος θερμοστάτη με υστέρηση
        if self.room_temperature >= self.upper_limit:
            self.turn_on()

        elif self.room_temperature <= self.lower_limit:
            self.turn_off()

        # Ενημέρωση ενεργού και άεργου ισχύος
        self.update_power()
