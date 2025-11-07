import numpy as np
import matplotlib.pyplot as plt

# Set up the path to find custom modules
import sys
import os
import pprint # Using PrettyPrint to make the output readable

# Get the absolute path to the directory containing the modules
module_path = os.path.abspath("C:\\Users\\tulik\\OneDrive\\Documents\\ClubWork\\AdAstra\\stellarEvolution")
if module_path not in sys.path:
    sys.path.insert(0, module_path)

# 1. Import the new API-style functions
from finalFinal import load_star_data, get_star_data

# 2. Define your data location
EXAMPLE_DIR = "C:\\Users\\tulik\\OneDrive\\Documents\\ClubWork\\AdAstra\\stellarEvolution\\stellarEvolution\\1M_pre_ms_to_wd\\1M_pre_ms_to_wd\\LOGS_all\\LOGS_all"

# 3. Load the data object ONCE
try:
    m11 = load_star_data(EXAMPLE_DIR)

    # --- TEST THE ONE AND ONLY: Get a time series of specific properties ---

    # 1. Get the full list of data points
    #    We don't need profile_properties, just the history data
    all_profile_data = get_star_data(m11, time_ind=(0,-1,1))

    # 2. Create empty lists to store the time series
    ages = []
    masses = []
    temperatures = []
    radii = []
    rgb=[]

    # 3. Loop through the results and extract the data
    if all_profile_data:
        for step_data in all_profile_data:
            ages.append(step_data["star_age_years"])
            masses.append(step_data["mass_solar"])
            temperatures.append(step_data["temperature_K"])
            radii.append(step_data["radius_solar"])
            rgb.append(step_data["color_rgb"])

        # 4. Print the first 5 values of each list to confirm
        print("\n--- Time Series Data Extracted ---")
        print(f"Length of timeseries: {len(ages)}; first age: {ages[0]} ; last age: {ages[-1]}")
        print(f"Ages: {ages[:5]}")
        print(f"Masses: {masses[:5]}")
        print(f"Temperatures: {temperatures[:5]}")
        print(f"Radii: {radii[:5]}")
        print(f"color_rgb:{rgb[:5]}")

        # You can now easily plot this data, for example:
        # plt.plot(ages, temperatures)
        # plt.xlabel("Star Age (years)")
        # plt.ylabel("Temperature (K)")
        # plt.show()
        
    else:
        print("No data found to extract.")

except FileNotFoundError as e:
    print(f"Error: {e}")
    print("Please make sure EXAMPLE_DIR is set correctly.")