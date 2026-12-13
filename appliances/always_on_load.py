
import random

from appliances.base_appliance import Appliance


class AlwaysOnLoad(Appliance):

    def __init__(self, model):

        super().__init__(
            model,
            name="Router",
            rated_power=12,
            power_factor=0.95
        )

        # Μικρές διακυμάνσεις στην κατανάλωση
        self.power_variation = 0.5

        # Το router ξεκινά ενεργοποιημένο
        self.turn_on()

    def step(self):

        # Μικρή τυχαία μεταβολή της ενεργού ισχύος
        variation = random.uniform(
            -self.power_variation,
            self.power_variation
        )

        self.active_power = self.rated_power + variation

        # Υπολογισμός άεργου ισχύος
        self.reactive_power = (
            self.active_power
            * (1 - self.power_factor ** 2) ** 0.5
            / self.power_factor
        )
