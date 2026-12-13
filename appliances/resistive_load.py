
from appliances.base_appliance import Appliance


class ResistiveLoad(Appliance):

    def __init__(self, model):

        super().__init__(
            model,
            name="Kettle",
            rated_power=2000,
            power_factor=1.0
        )

        # Διάρκεια λειτουργίας σε λεπτά
        self.min_duration = 3
        self.max_duration = 5

        # Πιθανότητα ενεργοποίησης ανά λεπτό
        self.start_probability = 0.015

        # Χρόνος λειτουργίας που απομένει
        self.remaining_time = 0

    def step(self):

        # Αν ο βραστήρας είναι απενεργοποιημένος
        if not self.is_on:

            if self.random.random() < self.start_probability:

                self.remaining_time = self.random.randint(
                    self.min_duration,
                    self.max_duration
                )

                self.turn_on()

        else:

            # Μείωση χρόνου λειτουργίας
            self.remaining_time -= 1

            # Απενεργοποίηση όταν ολοκληρωθεί η χρήση
            if self.remaining_time <= 0:
                self.turn_off()
