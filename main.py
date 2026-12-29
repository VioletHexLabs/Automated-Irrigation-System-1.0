
def should_water(plant, moisture):

    thresholds = {
        "tomatoes": 35,
        "lettuce": 45,
        "peppers": 30
    }

    if plant not in thresholds:
        return "Unknown plant"

    if moisture < thresholds[plant]:
        return "Water needed"

    else:
        return "Soil moisture sufficient"


plant = "tomatoes"
moisture = 25

decision = should_water(plant, moisture)

print("GARDEN IRRIGATION REPORT")
print("------------------------")
print("Plant:", plant)
print("Soil moisture:", moisture, "%")
print("Decision:", decision)

