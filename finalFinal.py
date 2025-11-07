import mesaPlot as mp
import numpy as np
import os # Added for path joining
import re # We still need this for the "profiles" string logic

def load_star_data(data_directory):
    """
    Loads and returns the MESA history object.
    This is the first step for any API call.
    
    Parameters
    ----------
    data_directory: str
        The path to the LOGS directory
    
    Returns
    -------
    mp.MESA object
    """
    if not os.path.isdir(data_directory):
        raise FileNotFoundError(f"Data directory not found: {data_directory}")
        
    m = mp.MESA()
    m.log_fold = data_directory
    m.loadHistory()
    print(f"MESA data loaded successfully from {data_directory}")
    return m

# # --- THIS IS THE KEY FUNCTION "LEARNED" FROM TULIPS.PY ---
# def find_profile(m, time_ind=0):
#     """Load closest MESA profile.
    
#     Loads the MESA profile closest to the time_ind given.
    
#     Parameters
#     ----------
#     m : object
#         mesaPlot object
    
#     time_ind: int
#         index of mesaPlot history
    
#     Returns
#     -------
#     m.prof : profile
#         MESA profile
#     """
#     model_number = m.hist.model_number[time_ind]
#     # This is the MESAplot function that reads the profile*.data file
#     m.loadProfile(num=model_number)
#     return m.prof

def check_time_indices(time_ind, star_age):
    """Check time indices.

    Check if time indices are correctly set and define start_ind and end_ind.
    
    Parameters
    ----------
    time_ind: int or tuple (start_index, end_index, step=1) or (start_index, end_index, step)
        If int: create the plot at the index `time_ind`.
    star_age: array
        Ages of star from MESA history file
    
    Returns
    -------
    np.array
        An array of indices to be processed.
    """
    if type(time_ind) is not tuple and type(time_ind) is not list and type(time_ind) is not np.ndarray:
        start_ind = int(time_ind)
        if start_ind < 0:
            start_ind += len(star_age)
        end_ind = start_ind
        ind_step = 1
    elif len(time_ind) == 2 or len(time_ind) == 3:
        start_ind = int(time_ind[0])
        end_ind = int(time_ind[1])

        # Make sure all indices are positive
        if start_ind < 0:
            start_ind += len(star_age)
        if end_ind < 0:
            end_ind += len(star_age)

        if start_ind == end_ind:
            # Issue warning when same values for start and end index
            raise Warning("No animation will be created because the start and end index have the same value")

        ind_step = 1
        if len(time_ind) == 3:
            ind_step = int(time_ind[2])
            if ind_step <= 0:
                raise ValueError("ind_step must be an integer larger than 0")
    else:
        raise TypeError("time_index must be an integer or a tuple of integers (start_ind, end_ind, step=1)")

    # This must return the array of indices for the loop to work.
    return np.arange(start_ind, end_ind + 1, ind_step)

# def get_indices_from_profiles(data_directory, history_model_numbers):
#     """
#     Scans the data directory for profile*.data files and returns the
#     corresponding row indices from the history data.
    
#     (This is the function from our previous conversation)
#     """
#     print(f"Scanning {data_directory} for profile files...")
#     profile_pattern = re.compile(r'^profile(\d+)\.data$')
#     profile_model_nums = set()
    
#     for filename in os.listdir(data_directory):
#         match = profile_pattern.match(filename)
#         if match:
#             profile_model_nums.add(int(match.group(1)))
            
#     if not profile_model_nums:
#         print("Warning: No profile files found.")
#         return np.array([])

#     print(f"Found {len(profile_model_nums)} profile files.")
#     mask = np.isin(history_model_numbers, list(profile_model_nums))
#     indices = np.where(mask)[0]
    
#     print(f"Matching {len(indices)} models in history data.")
#     return indices

def powerSpectrum(temperature):
    """Return the perceived RGB color of a blackbody at given temperature (K)."""
    # (Your original powerSpectrum function remains unchanged)
    # Constants
    h = 6.62607015e-34   # Planck constant (J·s)
    c = 2.99792458e8     # Speed of light (m/s)
    k = 1.380649e-23     # Boltzmann constant (J/K)
    wl = np.linspace(380e-9, 780e-9, 500)
    intensity = (2*h*c**2) / (wl**5 * (np.exp((h*c)/(wl*k*temperature)) - 1))
    if not np.all(np.isfinite(intensity)) or np.max(intensity) == 0:
        if temperature < 1000: return [0.0, 0.0, 0.0]
        else: return [1.0, 1.0, 1.0]
    intensity /= np.max(intensity)
    def cie_x(w):
        t1 = (w - 442.0) * ((w < 442.0)*0.0624 + (w >= 442.0)*0.0374)
        t2 = (w - 599.8) * ((w < 599.8)*0.0264 + (w >= 599.8)*0.0323)
        t3 = (w - 501.1) * ((w < 501.1)*0.0490 + (w >= 501.1)*0.0382)
        return 0.362*np.exp(-0.5*t1**2) + 1.056*np.exp(-0.5*t2**2) - 0.065*np.exp(-0.5*t3**2)
    def cie_y(w):
        t1 = (w - 568.8) * ((w < 568.8)*0.0213 + (w >= 568.8)*0.0247)
        t2 = (w - 530.9) * ((w < 530.9)*0.0613 + (w >= 530.9)*0.0322)
        return 0.821*np.exp(-0.5*t1**2) + 0.286*np.exp(-0.5*t2**2)
    def cie_z(w):
        t1 = (w - 437.0) * ((w < 437.0)*0.0845 + (w >= 437.0)*0.0278)
        t2 = (w - 459.0) * ((w < 459.0)*0.0385 + (w >= 459.0)*0.0725)
        return 1.217*np.exp(-0.5*t1**2) + 0.681*np.exp(-0.5*t2**2)
    wl_nm = wl * 1e9
    x_bar, y_bar, z_bar = cie_x(wl_nm), cie_y(wl_nm), cie_z(wl_nm)
    X = np.trapezoid(intensity * x_bar, wl)
    Y = np.trapezoid(intensity * y_bar, wl)
    Z = np.trapezoid(intensity * z_bar, wl)
    XYZ = np.array([X, Y, Z])
    if np.sum(XYZ) == 0: XYZ = np.array([1e-6, 1e-6, 1e-6])
    XYZ /= np.sum(XYZ)
    M = np.array([[ 3.2406, -1.5372, -0.4986], [-0.9689,  1.8758,  0.0415], [ 0.0557, -0.2040,  1.0570]])
    RGB_linear = np.dot(M, XYZ)
    RGB_linear = np.clip(RGB_linear, 0, None)
    def gamma_correct(v):
        return np.where(v <= 0.0031308, 12.92*v, 1.055*(v**(1/2.4)) - 0.055)
    RGB = gamma_correct(RGB_linear)
    max_val = np.max(RGB)
    if max_val > 0: RGB /= max_val
    RGB = np.clip(RGB, 0, 1)
    return RGB.tolist()

def get_star_data(mesa_data_object, time_ind, 
                  profile_properties=None, profile_raxis='mass'):
    """
    Main API-style function.
    Processes star data for a given index or time range and returns
    a JSON-friendly list of dictionaries.

    Parameters
    ----------
    mesa_data_object: The loaded MESA object (from load_star_data)
    time_ind: int, tuple (start, end, step), or the string "profiles"
    profile_properties: list of str, optional
        A list of column names to extract from the profile files
        (e.g., ['logRho', 'h1', 'he4']).
    profile_raxis: str, optional
        The radial coordinate to extract from the profile
        (e.g., 'mass', 'radius', 'logR').
    
    Returns
    -------
    list of dictionaries: Each dict contains data for one time step.
    """
    
    m = mesa_data_object
    star_age_full_array = m.hist.star_age
    
    # 1. Get the list of indices to process
    # if time_ind == "profiles":
    #     indices = get_indices_from_profiles(m.log_fold, m.hist.model_number)
    # else:
    indices = check_time_indices(time_ind, star_age_full_array)

    
    # 2. Pre-load full history arrays
    temp_array_K = 10**m.hist.log_Teff
    mass_array = m.hist.star_mass
    radius_array = 10**m.hist.log_R
    model_num_array = m.hist.model_number
    
    # 3. Loop over requested indices and build the result
    results_list = []
    for idx in indices:
        # Get history data for this index
        temp_K = temp_array_K[idx]
        rgb_color = powerSpectrum(temp_K)
        
        # Build the dictionary for this time step (with history data)
        step_data = {
            "index": int(idx),
            "model_number": int(model_num_array[idx]),
            "star_age_years": float(star_age_full_array[idx]),
            "temperature_K": float(temp_K),
            "mass_solar": float(mass_array[idx]),
            "radius_solar": float(radius_array[idx]),
            "color_rgb": rgb_color
        }
        
        # # --- NEW LOGIC: If profile data is requested, load it ---
        # if profile_properties:
        #     try:
        #         # Use the function from tulips.py to load the profile
        #         prof = find_profile(m, time_ind=idx)
                
        #         profile_data = {}
        #         # Add the radial coordinate array (e.g., 'mass')
        #         profile_data[profile_raxis] = prof.data[profile_raxis].tolist()
                
        #         # Add each requested property array
        #         for prop_name in profile_properties:
        #             if prop_name in prof.data.dtype.names:
        #                 profile_data[prop_name] = prof.data[prop_name].tolist()
        #             else:
        #                 print(f"Warning: Property '{prop_name}' not in profile {prof.model_number}")
        #                 profile_data[prop_name] = None
                
        #         # Add the profile data to the main step dictionary
        #         step_data["profile_data"] = profile_data
                
        #     except Exception as e:
        #         print(f"Error loading profile for index {idx} (model {step_data['model_number']}): {e}")
        #         step_data["profile_data"] = None
        
        results_list.append(step_data)
        
    return results_list