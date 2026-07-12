from datetime import datetime

river_stations = {
    'Sungai Klang KL': {'state': 'Selangor', 'wqi': 48.3, 'status': ''},
    'Sungai Muar':     {'state': 'Johor',    'wqi': 54.1, 'status': ''},
    'Sungai Perak':    {'state': 'Perak',    'wqi': 78.5, 'status': ''},
    'Sungai Pahang':   {'state': 'Pahang',   'wqi': 93.2, 'status': ''},
    'Sungai Sarawak':  {'state': 'Sarawak',  'wqi': 30.5, 'status': ''},
}

reading_log = []
DATA_FILE = "river_stations.txt"

def get_water_quality_status(wqi):
    if wqi > 92.7:
        return "Class I", "Clean"
    elif 76.5 < wqi <= 92.7:
        return "Class II", "Slightly Polluted"
    elif 51.9 < wqi <= 76.5:
        return "Class III", "Moderately Polluted"
    elif 31.0 < wqi <= 51.9:
        return "Class IV", "Polluted"
    else:
        return "Class V", "Heavily Polluted"
    
def assign_water_quality_status():
    for station_name, data in river_stations.items():
        wqi = data['wqi']
        classification, status = get_water_quality_status(wqi)
        data['status'] = f"{classification} ({status})"

def print_river_stations_table():
    assign_water_quality_status()
    print('\n' + '=' * 75)
    print(f"{'River Station':<25} | {'State':<15} | {'WQI':<10} | {'Status':<20}")
    print('-' * 75)
    for name, data in river_stations.items():
        print(f"{name:<25} | {data['state']:<15} | {data['wqi']:<10.1f} | {data['status']:<20}")
    print('=' * 75)
    
def add_or_update_station():
    station_name = input("Enter the river station name: ").strip()
    if not station_name:
        print("Error: Station name cannot be empty.")
        return
    state = input("Enter the state: ").strip()
    if not state:
        print("Error: State cannot be empty.")
        return

    try:
        wqi = float(input("Enter the WQI value (0-100): "))
        if wqi < 0 or wqi > 100:
            print("Error: WQI value must be between 0 and 100.")
            return
    except ValueError:
        print("Error: Invalid input. Please enter a valid number for the WQI value.")
        return
    
    if station_name in river_stations:
        river_stations[station_name]['state'] = state
        river_stations[station_name]['wqi'] = wqi
        print(f"Station {station_name} updated with new WQI: {wqi}.")
    else:   
        river_stations[station_name] = {'state': state, 'wqi': wqi, 'status': ''}
        print(f"New station {station_name} added.")
    
    assign_water_quality_status()
    print_river_stations_table()

def log_monitoring_reading():
    station_name = input("Enter the river station name: ").strip()
    if not station_name:
        print("Error: Station name cannot be empty.")
        return
        
    if station_name not in river_stations:
        print(f"Error: Station {station_name} not found.")    
        return

    try:
        wqi = float(input("Enter the WQI value (0-100): "))
        if wqi < 0 or wqi > 100:
            print("Error: WQI value must be between 0 and 100.")
            return
    except ValueError:
        print("Error: Invalid input. Please enter a valid number for the WQI value.")
        return

    timestamp = datetime.now()
    reading_log.append((timestamp, station_name, wqi))
    
    river_stations[station_name]['wqi'] = wqi
    assign_water_quality_status()
    
    print(f"Success: Reading logged successfully at {timestamp.strftime('%Y-%m-%d %H:%M:%S')}.")
    run_pollution_alert()
    
def run_pollution_alert():
    print("\n--- [System Alert Scan] ---")
    alert_triggered = False
    
    for name, data in river_stations.items():
        if data['wqi'] <= 51.9:
            print(f"[!] ALERT: {name} in {data['state']} is {data['status']} (WQI: {data['wqi']:.1f}).")
            alert_triggered = True
            
    if not alert_triggered:
        print("All monitored rivers are within acceptable quality levels.")
    print("----------------------------\n") 

def display_reading_log():
    print("\n--- Reading Log History ---")
    if not reading_log:
        print("No readings have been logged yet.")
    else:
        print(f"{'Timestamp':<20} | {'Station Name':<25} | {'WQI'}")
        print("-" * 55)
        for entry in reading_log:
            timestamp, station_name, wqi = entry
            print(f"{timestamp.strftime('%Y-%m-%d %H:%M:%S'):<20} | {station_name:<25} | {wqi:<10.1f}")
    print("---------------------------\n")

class RiverStation:
    def __init__(self, station_name, state, wqi):
        self.station_name = station_name
        self.state = state
        self.wqi = wqi

    def get_class_label(self):
        classification, description = get_water_quality_status(self.wqi)
        return f"{classification} ({description})"

    def display_summary(self):
        class_label = self.get_class_label()
        print(f"{self.station_name} | {self.state} | WQI: {self.wqi:.1f} | {class_label}")

def display_class_instances():
    print("\n[1. RiverStation Class Instances]")
    station_keys = list(river_stations.keys())
    if len(station_keys) >= 2:
        station_a = RiverStation(station_keys[0], river_stations[station_keys[0]]['state'], river_stations[station_keys[0]]['wqi'])
        station_b = RiverStation(station_keys[1], river_stations[station_keys[1]]['state'], river_stations[station_keys[1]]['wqi'])
        station_a.display_summary()
        station_b.display_summary()
    else:
        print("Insufficient station data to instantiate objects.")

def calculate_state_averages():
    print("\n[2. State-wise Average Water Quality Ranking (Cleanest First)]")
    state_groups = {}
    for name, data in river_stations.items():
        st = data['state']
        if st not in state_groups:
            state_groups[st] = []
        state_groups[st].append(data['wqi'])

    state_averages = []
    for st, wqis in state_groups.items():
        avg_wqi = sum(wqis) / len(wqis)
        state_averages.append((st, avg_wqi))

    state_averages.sort(key=lambda x: x[1], reverse=True)
    for rank, (st, avg) in enumerate(state_averages, 1):
        print(f" Rank {rank}: {st:<15} Average WQI: {avg:.2f}")

def calculate_historical_trends():
    print("\n[3. Historical Fluctuations Tracking]")
    historical_map = {}
    for ts, name, val in reading_log:
        if name not in historical_map:
            historical_map[name] = []
        historical_map[name].append(val)

    valid_trends = {}
    for name, values in historical_map.items():
        if len(values) >= 2:
            improvement = max(values) - min(values)
            valid_trends[name] = improvement

    if not valid_trends:
        print("Insufficient data for trend analysis. Please log more readings.")
    else:
        best_station = max(valid_trends, key=valid_trends.get)
        worst_station = min(valid_trends, key=valid_trends.get)
        print(f" Greatest Improvement: {best_station} (Range Metric: {valid_trends[best_station]:.1f})")
        print(f" Least Improvement/Decline: {worst_station} (Range Metric: {valid_trends[worst_station]:.1f})")

def display_class_distribution():
    print("\n[4. Distribution Spread Summary Table]")
    distribution = {"Class I": 0, "Class II": 0, "Class III": 0, "Class IV": 0, "Class V": 0}
    
    for name, data in river_stations.items():
        cls, _ = get_water_quality_status(data['wqi'])
        if cls in distribution:
            distribution[cls] += 1

    print(f"{'Class Level':<15} | {'Station Count':<12}")
    print("-" * 30)
    for cls_name, count in distribution.items():
        print(f"{cls_name:<15} | {count:<12}")

def trend_analysis():
    print("\n" + "=" * 20 + " TREND ANALYSIS REPORT " + "=" * 20)
    display_class_instances()
    calculate_state_averages()
    calculate_historical_trends()
    display_class_distribution()
    print("=" * 63 + "\n")

def export_to_text_file():
    try:
        with open(DATA_FILE, 'w', encoding='utf-8') as file:
            for name, data in river_stations.items():
                file.write(f"{name}, {data['state']}, {data['wqi']:.1f}, {data['status']}\n")
        print(f"Success: Database successfully saved to '{DATA_FILE}'.")
    except PermissionError:
        print("PermissionError: Cannot write to disk. Access restrictions prevent file modification.")
    except Exception as e:
        print(f"Unexpected File Write Error: {e}")

def load_from_text_file():
    try:
        loaded_stations = {}
        with open(DATA_FILE, 'r', encoding='utf-8') as file:
            for line_idx, line in enumerate(file, 1):
                clean_line = line.strip()
                if not clean_line:
                    continue
                
                tokens = [t.strip() for t in clean_line.split(',')]
                if len(tokens) < 3:
                    print(f"Data Warning: Line {line_idx} skipped due to structural missing fields.")
                    continue
                
                station_name, state, wqi_str = tokens[0], tokens[1], tokens[2]
            
                try:
                    wqi_val = float(wqi_str)
                except ValueError:
                    print(f"ValueError: Non-numeric WQI data '{wqi_str}' found on line {line_idx}.")
                    raise ValueError 
                
                loaded_stations[station_name] = {'state': state, 'wqi': wqi_val, 'status': ''}

        global river_stations
        river_stations = loaded_stations
        
        assign_water_quality_status()
        print(f"Success: System state loaded from '{DATA_FILE}'. Active records restored.")
        print_river_stations_table()

    except FileNotFoundError:
        print(f"FileNotFoundError: The file '{DATA_FILE}' does not exist to complete loading process.")
    except ValueError:
        print("Process Aborted: File contains corrupted formatting. Recovery operations aborted.")
    except PermissionError:
        print("PermissionError: Read access denied for reading disk array records.")
    except Exception as e:
        print(f"Unexpected File Read Error: {e}")

def display_menu_options():
    while True:
        print("\n======= Main Menu =======")
        print("1. Classify All Stations      (Part 1)")
        print("2. Add / Update Station       (Part 1)")
        print("3. Log Monitoring Reading     (Part 2)")
        print("4. View Reading History       (Part 2)")
        print("5. Trend Analysis             (Part 3)")
        print("6. Export Report              (Part 4)")
        print("7. Load Data from File        (Part 4)")
        print("0. Exit")
        print("=========================")
        
        choice = input("Enter your choice: ").strip()
        
        if choice == '1':
            assign_water_quality_status()
            print_river_stations_table()
            
        elif choice == '2':
            add_or_update_station()

        elif choice == '3':
            log_monitoring_reading()

        elif choice == '4':
            display_reading_log()

        elif choice == '5':
            trend_analysis()

        elif choice == '6':
            export_to_text_file()
            
        elif choice == '7':
            load_from_text_file()
        
        elif choice == '0':
            print("Exiting the program.")
            break
        
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    assign_water_quality_status()
    display_menu_options()