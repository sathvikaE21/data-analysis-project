
import pandas as pd
import matplotlib.pyplot as plt

asia_transport_data = pd.DataFrame({
    "Country": ["India", "China", "Japan", "South Korea", "Indonesia",
                "Thailand", "Vietnam", "Malaysia", "Philippines", "Bangladesh",
                "Pakistan", "Sri Lanka", "Nepal", "Singapore", "Hong Kong"],

    "Vehicles_per_1000": [22, 173, 591, 376, 99, 204, 23, 361, 28, 3, 18, 62, 9, 149, 78],
    "Public_Transport_Use": [45, 30, 40, 42, 42, 35, 25, 20, 50, 60, 40, 55, 40, 65, 80],
    "EV_Adoption_Pct": [0.8, 5.1, 1.2, 2.3, 0.1, 0.5, 0.3, 0.4, 0.1, 0.05, 0.1, 0.2, 0.1, 4.2, 3.8],
    "Transport_CO2_MT": [300, 900, 350, 150, 150, 80, 50, 70, 40, 25, 45, 15, 5, 20, 15],
    "Air_Quality_PM2.5": [83.3, 39.1, 11.4, 24.5, 34.3, 26.4, 27.2, 19.5, 18.7, 65.8, 59.0, 22.8, 46.2, 13.7, 20.3],
    "Urban_Congestion_Index": [53, 48, 39, 45, 61, 57, 55, 49, 58, 67, 52, 50, 51, 35, 42]
})

asia_transport_data["CO2_Impact_Level"] = pd.cut(
    asia_transport_data["Transport_CO2_MT"],
    bins=[-1, 99, 499, float("inf")],
    labels=["Low CO2 Impact", "Medium CO2 Impact", "High CO2 Impact"]
)

colors = {
    "Low CO2 Impact": "green",
    "Medium CO2 Impact": "orange",
    "High CO2 Impact": "red"
}

plt.figure(figsize=(13, 8))

for level, color in colors.items():

    subset = asia_transport_data[
        asia_transport_data["CO2_Impact_Level"] == level
    ]

    plt.scatter(
        subset["Vehicles_per_1000"],
        subset["Air_Quality_PM2.5"],
        s=subset["Transport_CO2_MT"] * 3,
        c=color,
        label=level,
        alpha=0.65,
        edgecolors="black",
        linewidths=1
    )

for i, row in asia_transport_data.iterrows():
    plt.annotate(
        row["Country"],
        (row["Vehicles_per_1000"], row["Air_Quality_PM2.5"]),
        xytext=(5, 5),
        textcoords="offset points",
        fontsize=8
    )

plt.xlabel("Vehicles per 1000 People")
plt.ylabel("PM2.5 Air Pollution (µg/m³)")

plt.title(
    "ASIAN TRANSPORTATION ENVIRONMENTAL IMPACT\n"
    "Vehicle Density vs Air Pollution"
)

plt.legend(title="CO2 Impact Level")
plt.grid(alpha=0.3)

plt.tight_layout()
plt.show()


# Print dataset information
print("🌏 ASIAN TRANSPORTATION ENVIRONMENTAL DATASET")
print("=============================================")
print("Total Countries:", len(asia_transport_data))

print("\nCO2 IMPACT LEVELS:")

print(
    "High Impact (>500 MT):",
    sum(asia_transport_data["Transport_CO2_MT"] >= 500),
    "countries"
)

print(
    "Medium Impact (100-500 MT):",
    sum(
        (asia_transport_data["Transport_CO2_MT"] >= 100) &
        (asia_transport_data["Transport_CO2_MT"] < 500)
    ),
    "countries"
)

print(
    "Low Impact (<100 MT):",
    sum(asia_transport_data["Transport_CO2_MT"] < 100),
    "countries"
)

print("\nKEY INSIGHTS:")
print("• Country names are displayed beside each point")
print("• Bubble size = Total CO2 emissions")
print("• Color = Environmental impact level")
print("• India shows critical pollution despite low vehicle density")
