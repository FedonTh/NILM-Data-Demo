
import mesa
import math

from appliances.refrigerator import Refrigerator
from appliances.air_conditioner import AirConditioner
from appliances.washing_machine import WashingMachine
from appliances.resistive_load import ResistiveLoad
from appliances.always_on_load import AlwaysOnLoad


class HouseholdModel(mesa.Model):

    def __init__(self, seed=None):

        super().__init__(seed=seed)

        # Διάρκεια προσομοίωσης
        self.total_minutes = 10 * 24 * 60

        # Τρέχων χρόνος προσομοίωσης
        self.minute = 0

        # Εξωτερική θερμοκρασία
        self.outdoor_temperature = 24.0
        self.daily_temperature_variation = 0.0

        # Καταγραφή συμβάντων
        self.events = []

        # Δημιουργία συσκευών (Agents)
        self.refrigerator = Refrigerator(self)
        self.air_conditioner = AirConditioner(self)
        self.washing_machine = WashingMachine(self)
        self.kettle = ResistiveLoad(self)
        self.router = AlwaysOnLoad(self)

        # Συλλογή δεδομένων με το DataCollector του Mesa
        self.datacollector = mesa.DataCollector(

            model_reporters={

                "Minute": lambda m: m.minute,

                "Outdoor_Temperature":
                    lambda m: m.outdoor_temperature,

                "Refrigerator_Temperature":
                    lambda m: m.refrigerator.temperature,

                "Room_Temperature":
                    lambda m: m.air_conditioner.room_temperature,

                "Refrigerator_P":
                    lambda m: m.refrigerator.active_power,

                "AirConditioner_P":
                    lambda m: m.air_conditioner.active_power,

                "WashingMachine_P":
                    lambda m: m.washing_machine.active_power,

                "Kettle_P":
                    lambda m: m.kettle.active_power,

                "Router_P":
                    lambda m: m.router.active_power,

                "Total_P":
                    lambda m: m.total_active_power(),

                "Total_Q":
                    lambda m: m.total_reactive_power()
            }
        )

    def update_outdoor_temperature(self):

        # Νέα τυχαία απόκλιση κάθε ημέρα
        if self.minute % 1440 == 0:

            self.daily_temperature_variation = (
                self.random.uniform(-2, 2)
            )

        # Ώρα της ημέρας (0-24)
        hour = (self.minute % 1440) / 60

        # Ημερήσιο ημιτονοειδές μοτίβο θερμοκρασίας
        self.outdoor_temperature = (
            24
            + 6 * math.sin(2 * math.pi * (hour - 9) / 24)
            + self.daily_temperature_variation
        )

    def total_active_power(self):

        return sum(
            agent.active_power
            for agent in self.agents
        )

    def total_reactive_power(self):

        return sum(
            agent.reactive_power
            for agent in self.agents
        )

    def record_event(self, agent, event_type, details=None):

        self.events.append({

            "minute": self.minute,
            "device": agent.name,
            "event": event_type,
            "details": details

        })

    def step(self):

        # 1. Ενημέρωση εξωτερικής θερμοκρασίας
        self.update_outdoor_temperature()

        # 2. Εκτέλεση όλων των Agents
        self.agents.do("step")

        # 3. Συλλογή δεδομένων
        self.datacollector.collect(self)

        # 4. Μετάβαση στο επόμενο λεπτό
        self.minute += 1
