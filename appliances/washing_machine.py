
from appliances.base_appliance import Appliance


class WashingMachine(Appliance):

    def __init__(self, model):

        super().__init__(
            model,
            name="Washing Machine",
            rated_power=2000,
            power_factor=0.95
        )

        # Στάδια προγράμματος πλυντηρίου
        # (Όνομα σταδίου, διάρκεια σε λεπτά, ισχύς σε Watt, PF)

        self.cycle = [
            ("Filling", 5, 50, 0.95),
            ("Heating", 15, 2000, 0.98),
            ("Washing", 20, 300, 0.80),
            ("Rinsing", 15, 100, 0.90),
            ("Spinning", 10, 500, 0.85)
        ]

        # Κατάσταση προγράμματος
        self.current_stage = -1
        self.stage_time = 0

        self.is_running = False

        # Πιθανότητα έναρξης ανά λεπτό
        self.start_probability = 0.002

    def start_cycle(self):

        if not self.is_running:

            self.is_running = True
            self.current_stage = 0
            self.stage_time = 0

            stage_name, duration, power, pf = self.cycle[0]

            self.rated_power = power
            self.power_factor = pf

            self.turn_on()

            self.model.record_event(self, "TRANSITION", stage_name)

    def step(self):

        # Αν δεν εκτελείται πρόγραμμα, ελέγχουμε αν θα ξεκινήσει
        if not self.is_running:

            if self.random.random() < self.start_probability:
                self.start_cycle()

            return

        # Ενημέρωση χρόνου τρέχοντος σταδίου
        self.stage_time += 1

        stage_name, duration, power, pf = self.cycle[self.current_stage]

        # Έλεγχος ολοκλήρωσης σταδίου
        if self.stage_time >= duration:

            self.current_stage += 1
            self.stage_time = 0

            # Έλεγχος ολοκλήρωσης ολόκληρου προγράμματος
            if self.current_stage >= len(self.cycle):

                self.is_running = False
                self.turn_off()
                return

            # Μετάβαση στο επόμενο στάδιο
            stage_name, duration, power, pf = self.cycle[self.current_stage]

            self.rated_power = power
            self.power_factor = pf

            self.update_power()

            self.model.record_event(self, "TRANSITION", stage_name)
