# Lesson 4 - Reading and Writing CSV Files
import csv

# Function to read well data from CSV file
def read_wells(filename):

    wells = []

    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                well = {
                    "name":       row["name"],
                    "oil_rate":   float(row["oil_rate"]),
                    "water_rate": float(row["water_rate"]),
                    "gas_rate":   float(row["gas_rate"]),
                    "oil_price":  float(row["oil_price"])
                }
                wells.append(well)

            except ValueError:
                print("WARNING: Skipping row for", row["name"], "- invalid data found")

    return wells

# Test it
wells = read_wells("wells.csv")
print("Wells loaded:", len(wells))
for well in wells:
    print(well["name"], "| Oil Rate:", well["oil_rate"], "bopd")
    # Function to analyse each well
def analyse_wells(wells):

    results = []

    for well in wells:

        name  = well["name"]
        oil   = well["oil_rate"]
        water = well["water_rate"]
        price = well["oil_price"]

        # Calculations
        total          = oil + water
        wcut           = round((water / total) * 100, 2)
        daily_revenue  = round(oil * price, 2)
        monthly_revenue = round(daily_revenue * 30, 2)

        # Status
        if wcut > 70:
            status = "CRITICAL"
        elif wcut > 50:
            status = "WARNING"
        elif wcut > 30:
            status = "MONITOR"
        else:
            status = "GOOD"

        # Store result
        result = {
            "name":             name,
            "water_cut":        wcut,
            "status":           status,
            "daily_revenue":    daily_revenue,
            "monthly_revenue":  monthly_revenue
        }
        results.append(result)

    return results

# Run analysis
results = analyse_wells(wells)

print("")
print("=== FIELD ANALYSIS REPORT ===")
print("")

for r in results:
    print(f"Well: {r['name']} | Water Cut: {r['water_cut']}% | Status: {r['status']} | Monthly Revenue: ${r['monthly_revenue']}")
    # Function to save results to a new CSV file
def save_report(results, filename):

    with open(filename, "w", newline="") as file:
        
        # Define column headers
        headers = ["name", "water_cut", "status", 
                   "daily_revenue", "monthly_revenue"]
        
        writer = csv.DictWriter(file, fieldnames=headers)
        
        # Write headers first
        writer.writeheader()
        
        # Write each well result
        for result in results:
            writer.writerow(result)

    print("")
    print(f"Report saved to {filename}")

# Save the report
save_report(results, "field_report.csv")
# Complete pipeline function
def run_pipeline(input_file, output_file):
    
    print("=== WELL ANALYSIS PIPELINE ===")
    print("")
    
    # Step 1 - Read data
    print("Step 1: Reading well data from", input_file)
    wells = read_wells(input_file)
    print("        Loaded", len(wells), "wells ✓")
    
    # Step 2 - Analyse
    print("Step 2: Running analysis...")
    results = analyse_wells(wells)
    print("        Analysis complete ✓")
    
    # Step 3 - Save
    print("Step 3: Saving report to", output_file)
    save_report(results, output_file)
    print("        Report saved ✓")
    
    print("")
    print("Pipeline complete! Check", output_file, "for results.")

# Run the full pipeline
run_pipeline("wells.csv", "field_report.csv")