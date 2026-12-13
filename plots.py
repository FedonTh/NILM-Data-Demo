
import pandas as pd
import matplotlib.pyplot as plt


# Φόρτωση δεδομένων προσομοίωσης
data = pd.read_csv("data/simulation_data.csv")


# 1. Συνολική ενεργός ισχύς
plt.figure(figsize=(14, 5))

plt.plot(data["Minute"], data["Total_P"])

plt.title("Total Household Active Power")
plt.xlabel("Time (minutes)")
plt.ylabel("Active Power (W)")

plt.grid()
plt.tight_layout()

plt.savefig("data/total_power.png")
plt.show()


# 2. Ενεργός ισχύς ανά συσκευή
plt.figure(figsize=(14, 6))

plt.plot(data["Minute"], data["Refrigerator_P"], label="Refrigerator")
plt.plot(data["Minute"], data["AirConditioner_P"], label="Air Conditioner")
plt.plot(data["Minute"], data["WashingMachine_P"], label="Washing Machine")
plt.plot(data["Minute"], data["Kettle_P"], label="Kettle")
plt.plot(data["Minute"], data["Router_P"], label="Router")

plt.title("Active Power per Appliance")
plt.xlabel("Time (minutes)")
plt.ylabel("Active Power (W)")

plt.legend()
plt.grid()
plt.tight_layout()

plt.savefig("data/appliance_power.png")
plt.show()


# 3. Εξωτερική θερμοκρασία
plt.figure(figsize=(14, 5))

plt.plot(data["Minute"], data["Outdoor_Temperature"])

plt.title("Outdoor Temperature")
plt.xlabel("Time (minutes)")
plt.ylabel("Temperature (°C)")

plt.grid()
plt.tight_layout()

plt.savefig("data/outdoor_temperature.png")
plt.show()


# 4. Θερμοκρασίες ψυγείου και δωματίου
plt.figure(figsize=(14, 5))

plt.plot(
    data["Minute"],
    data["Refrigerator_Temperature"],
    label="Refrigerator"
)

plt.plot(
    data["Minute"],
    data["Room_Temperature"],
    label="Room"
)

plt.title("Indoor Temperatures")
plt.xlabel("Time (minutes)")
plt.ylabel("Temperature (°C)")

plt.legend()
plt.grid()
plt.tight_layout()

plt.savefig("data/indoor_temperatures.png")
plt.show()

# 5. Συνολική κατανάλωση ενέργειας

# Ενέργεια που καταναλώνεται ανά λεπτό (kWh)
data["Energy_kWh"] = data["Total_P"] / (60 * 1000)

# Αθροιστική συνολική κατανάλωση
data["Cumulative_Energy_kWh"] = data["Energy_kWh"].cumsum()

# Δημιουργία γραφήματος
plt.figure(figsize=(14, 5))

plt.plot(
    data["Minute"],
    data["Cumulative_Energy_kWh"],
    label="Total Energy Consumption"
)

plt.title("Cumulative Household Energy Consumption")
plt.xlabel("Time (minutes)")
plt.ylabel("Energy Consumption (kWh)")
plt.legend()
plt.grid()
plt.tight_layout()

plt.savefig("data/total_energy.png")
plt.show()

print(
    "Total Energy Consumption:",
    round(data["Cumulative_Energy_kWh"].iloc[-1], 2),
    "kWh"
)

print("All plots generated successfully!")
