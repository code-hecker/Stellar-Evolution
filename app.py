from flask import Flask, request, jsonify
from finalFinal import load_star_data 
from finalFinal import get_star_data  # matches your core loading function

app = Flask(__name__)

# For CORS when serving frontend from another port or domain
from flask_cors import CORS
CORS(app)

# @app.route('/api/stellar', methods=['POST']) 
# def get_time():
#     time = float(request.get_json())
    
#     #print(time)
#     #return jsonify({"time":time, "failed":False, "Radius": time/10})

@app.route('/api/stellar', methods=['POST'])
def get_stellardata():
    # Get time as string from query parameter, default is "0"
    # timeraw = request.args.get('timeraw', default="0", type=str)
    timeraw = float(request.get_json()['time'])
    timeind = int(timeraw)
    # Parse timeraw to int or tuple for range support
    # if ',' in timeraw:
    #     timeind = tuple(map(int, timeraw.split(',')))
    # else:
    #     timeind = int(timeraw)
    
    try:
        # Load master data (star evolution dataset)
        #EXAMPLE_DIR = "C:\\Users\\tulik\\OneDrive\\Documents\\ClubWork\\AdAstra\\StellarEvolutionSim\\single_11Msun\\LOGS"
        EXAMPLE_DIR = "C:\\Users\\tulik\\OneDrive\\Documents\\ClubWork\\AdAstra\\StellarEvolutionSim\\1M_pre_ms_to_wd\\1M_pre_ms_to_wd\\LOGS_all\\LOGS_all" 
        mesadata = load_star_data(EXAMPLE_DIR)
        # Extract required step data for given time
        results = get_star_data(mesadata, timeind)[0]
        radius = results["radius_solar"]
        age = results["star_age_years"]
        temperature = results["temperature_K"]
        color = results["color_rgb"]
        # Returns data like your results_list with radius, color, etc.
        return jsonify({"time":timeind, "failed":False, "radius": radius, "age": age, "temperature": temperature, "color": color})
    except Exception as e:  
        return jsonify({"error": str(e)}), 400
    
if __name__ == '__main__':
    app.run(debug=True)




