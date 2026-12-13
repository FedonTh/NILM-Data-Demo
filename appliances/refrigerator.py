
from appliances.base_appliance import Appliance


class Refrigerator(Appliance):

    def __init__(self, model):

        # Βασικά χαρακτηριστικά ψυγείου
        super().__init__(
            model,
            name="Refrigerator",
            rated_power=150,
            power_factor=0.85
        )

        # Θερμικές παράμετροι
        self.temperature = 4.0       # Αρχική εσωτερική θερμοκρασία (°C)
        self.ambient_temperature = 25.0

        self.thermal_resistance = 4.0
        self.thermal_capacitance = 10000.0

        # Όρια θερμοστάτη
        self.upper_limit = 5.0
        self.lower_limit = 3.0

    def step(self):

        # Λήψη εξωτερικής θερμοκρασίας από το μοντέλο
        self.ambient_temperature = self.model.outdoor_temperature

        # Θερμική μεταβολή ανά λεπτό
        dt = 60  # seconds

        # Απλοποιημένο θερμικό μοντέλο RC
        thermal_change = (
            (self.ambient_temperature - self.temperature)
            / (self.thermal_resistance * self.thermal_capacitance)
        )

        # Επίδραση του συμπιεστή στην ψύξη
        cooling_effect = 0.0008 if self.is_on else 0.0

        self.temperature += (
            thermal_change - cooling_effect
        ) * dt

        # Έλεγχος θερμοστάτη με υστέρηση
        if self.temperature >= self.upper_limit:
            self.turn_on()

        elif self.temperature <= self.lower_limit:
            self.turn_off()

        # Ενημέρωση ισχύος
        self.update_power()
