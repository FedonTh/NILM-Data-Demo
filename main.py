
import pandas as pd
from pathlib import Path

from model import HouseholdModel


def main():

    # Δημιουργία φακέλου αποθήκευσης
    data_folder = Path("data")
    data_folder.mkdir(exist_ok=True)

    # Δημιουργία μοντέλου
    model = HouseholdModel(seed=42)

    print("Starting household simulation...")

    # Εκτέλεση προσομοίωσης για 10 ημέρες
    for step in range(model.total_minutes):

        model.step()

        # Εμφάνιση προόδου ανά ημέρα
        if (step + 1) % 1440 == 0:

            day = (step + 1) // 1440

            print(f"Completed day {day}/10")

    print("Simulation completed!")

    # Λήψη δεδομένων από το DataCollector
    simulation_data = model.datacollector.get_model_vars_dataframe()

    # Αποθήκευση μετρήσεων σε CSV
    simulation_data.to_csv(
        data_folder / "simulation_data.csv",
        index=False
    )

    # Λήψη συμβάντων
    events_data = pd.DataFrame(model.events)

    # Αποθήκευση συμβάντων σε CSV
    events_data.to_csv(
        data_folder / "events.csv",
        index=False
    )

    print("\nFiles saved successfully!")
    print("simulation_data.csv")
    print("events.csv")

    print("\nSimulation summary:")
    print(f"Total measurements: {len(simulation_data)}")
    print(f"Total events: {len(events_data)}")


if __name__ == "__main__":
    main()
