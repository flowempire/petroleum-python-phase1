# Lesson 3 - Dictionaries and User Input

print("Script is starting...")

# Well data
wells = [
    {"name": "Rose-1", "oil_rate": 850,  "water_rate": 520},
    {"name": "Rose-2", "oil_rate": 600,  "water_rate": 800},
    {"name": "Rose-3", "oil_rate": 1200, "water_rate": 180},
    {"name": "Rose-4", "oil_rate": 300,  "water_rate": 900},
    {"name": "Rose-5", "oil_rate": 950,  "water_rate": 400},
]

# Function to check one well
def check_well(well):
    name  = well["name"]
    oil   = well["oil_rate"]
    water = well["water_rate"]

    total = oil + water
    wcut  = round((water / total) * 100, 2)

    if wcut > 70:
        status = "CRITICAL"
    elif wcut > 50:
        status = "WARNING"
    elif wcut > 30:
        status = "MONITOR"
    else:
        status = "GOOD"

    return name, wcut, status

# Function to generate full field report
def field_report(wells):

    print("")
    print("=== FIELD PRODUCTION REPORT ===")
    print("")

    total_wells    = 0
    critical_wells = 0

    for well in wells:

        name, wcut, status = check_well(well)

        print("Well:", name, "| Water Cut:", wcut, "% | Status:", status)

        if status == "CRITICAL":
            print("   ⚠ ACTION REQUIRED:", name, "must be reviewed immediately")
            critical_wells += 1

        total_wells += 1

    print("")
    print("=== SUMMARY ===")
    print("Total Wells Checked:", total_wells)
    print("Critical Wells:", critical_wells)
    print("Wells Performing Fine:", total_wells - critical_wells)

# THIS LINE is outside the function - this is what runs everything
# Function to get well data from user
def add_well():
    print("")
    print("=== ADD A NEW WELL ===")
    name  = input("Enter well name: ")
    oil   = float(input("Enter oil rate (bopd): "))
    water = float(input("Enter water rate (bwpd): "))

    new_well = {
        "name": name,
        "oil_rate": oil,
        "water_rate": water
    }

    return new_well
# Ask user to add a new well
new_well = add_well()
wells.append(new_well)

# Run report on all wells including the new one
field_report(wells)