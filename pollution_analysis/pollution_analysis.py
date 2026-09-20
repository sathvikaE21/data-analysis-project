import pandas as pd
import plotly.express as px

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

asia_transport_data["Hover_Text"] = (
    "<b>" + asia_transport_data["Country"] + "</b><br>" +
    "Vehicles/1000: " + asia_transport_data["Vehicles_per_1000"].astype(str) + "<br>" +
    "PM2.5: " + asia_transport_data["Air_Quality_PM2.5"].astype(str) + " µg/m³<br>" +
    "CO2 Emissions: " + asia_transport_data["Transport_CO2_MT"].astype(str) + " Million Tons<br>" +
    "Public Transport: " + asia_transport_data["Public_Transport_Use"].astype(str) + "%<br>" +
    "EV Adoption: " + asia_transport_data["EV_Adoption_Pct"].astype(str) + "%<br>" +
    "Congestion Index: " + asia_transport_data["Urban_Congestion_Index"].astype(str)
)

fig = px.scatter(
    asia_transport_data,
    x="Vehicles_per_1000",
    y="Air_Quality_PM2.5",
    size="Transport_CO2_MT",
    color="CO2_Impact_Level",
    hover_name="Country",
    hover_data={"Hover_Text": True, "Transport_CO2_MT": False},
    size_max=40,
    labels={
        "Vehicles_per_1000": "Vehicles per 1000 People",
        "Air_Quality_PM2.5": "PM2.5 Air Pollution (µg/m³)"
    },
    title="ASIAN TRANSPORTATION ENVIRONMENTAL IMPACT<br><sup>Vehicle Density vs Air Pollution - Hover for Details</sup>"
)

fig.update_traces(marker=dict(line=dict(width=1, color="black")))
fig.show()

print("🌏 ASIAN TRANSPORTATION ENVIRONMENTAL DATASET")
print("=============================================")
print("Total Countries:", len(asia_transport_data))
print("\nCO2 IMPACT LEVELS:")
print("High Impact (>500 MT):", sum(asia_transport_data["Transport_CO2_MT"] >= 500), "countries")
print("Medium Impact (100-500 MT):", sum((asia_transport_data["Transport_CO2_MT"] >= 100) & (asia_transport_data["Transport_CO2_MT"] < 500)), "countries")
print("Low Impact (<100 MT):", sum(asia_transport_data["Transport_CO2_MT"] < 100), "countries")

print("\nKEY INSIGHTS:")
print("• Hover over any point to see detailed values")
print("• Bubble size = Total CO2 emissions")
print("• Color = Environmental impact level")
print("• India shows critical pollution despite low vehicle density")
