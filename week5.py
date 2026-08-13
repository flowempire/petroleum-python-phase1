# Lesson 5 - Error Handling

well = {
    "name": "Rose-8",
    "oil_rate": "not a number",
    "water_rate": 300
}

# Safely try the calculation
try:
    total = well["oil_rate"] + well["water_rate"]
    print("Total fluid:", total)

except TypeError:
    print("ERROR: Well", well["name"], "has invalid oil_rate data - skipping this well")