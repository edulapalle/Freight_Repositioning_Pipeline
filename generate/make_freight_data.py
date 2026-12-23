'''
This is for generating synthetic freight data 
'''


import random 
import argparse 
import time
import datetime as dt
import csv



def generate_loads(num_loads, seed=None): #note, should this cost prices  come from the market rates data ?
    '''
    loads	--> Grain: one row per load -->	load_id, origin, destination, pickup_ts, delivery_ts, equipment, miles, cost
    '''
    if seed != None:
        random.seed(seed)
    origin_list = ['Chicago', 'Detroit', 'Dallas', 'New York', 'Las Vegas', 'Miami', 'New Jersey']
    # destination_list = [i for i in origin_list if i != origin]
    # destination_list = ['Chicago', 'Detroit', 'Dallas', 'New York', 'Las Vegas', 'Miami', 'New Jersey']
    equipment_list = ['Tractor', 'Trailer', 'Rail']

    records = []
    base_date = dt.datetime(2026, 1, 1)

    for i in range(0,num_loads):
        origin = random.choice(origin_list)
        destination = random.choice([i for i in origin_list if i != origin])
        pickup_ts = base_date + dt.timedelta(days=random.randint(0, 364))
        delivery_ts = pickup_ts + dt.timedelta(days = random.randint(1,30))
        equipment = random.choice(equipment_list)
        miles = random.randint(50,1000)
        cost = round(miles * random.uniform(1.15, 1.40),2)
        # Rounded to 2 decimal places

        records.append({
            "load_id": i,
            "origin": origin,
            "destination": destination,
            "pickup_ts": pickup_ts,
            "delivery_ts": delivery_ts,
            "equipment": equipment,
            "miles": miles,
            "cost": cost
        })
    return records

def generate_market_rates(num_lanes, seed=None):
    '''
    market_rates --> Grain: lane × date	--> lane, date, rate_per_mile
    '''
    if seed != None:
        random.seed(seed)
    origin_list = ['Chicago', 'Detroit', 'Dallas', 'NY', 'LV', 'Miami', 'NJ']
    destination_list = ['Chicago', 'Detroit', 'Dallas', 'NY', 'LV', 'Miami', 'NJ']

    records = []
    base_date = dt.datetime(2026, 1, 1)

    for i in range(0,num_lanes):
        origin = random.choice(origin_list)
        lane = f"{origin[:2]}{random.choice([i for i in origin_list if i != origin])[:2]}"
        date = base_date + dt.timedelta(days=random.randint(0, 364))
        rate_per_mile = round(random.uniform(1.15, 1.40),2)
        # Rounded to 2 decimal places

        records.append({
            "lane": lane,
            "date": date,
            "rate_per_mile" : rate_per_mile
        })
    return records

def generate_capacity(nums, seed=None):
    '''
    capacity --> Grain:	terminal × date -->	terminal, date, available_trucks
    '''
    if seed != None:
        random.seed(seed)
    origin_list = ['Chicago', 'Detroit', 'Dallas', 'NY', 'LV', 'Miami', 'NJ']

    records = []
    base_date = dt.datetime(2026, 1, 1)

    for i in range(0,nums):
        terminal = random.choice(origin_list)
        date = base_date + dt.timedelta(days=random.randint(0, 364))
        available_trucks = random.randint(50,200)
        

        records.append({
            "terminal": terminal,
            "date": date,
            "available_trucks" : available_trucks
        })
    return records

def main():
    # 1. Initialize the parser
    parser_loads = argparse.ArgumentParser(description="Generate synthetic Loads data.")

    # 2. Add arguments
    parser_loads.add_argument(
        "-n", "--num-rows", 
        type=int, 
        default=100, 
        help="Number of synthetic Loads rows to generate (default: 100)"
    )
    parser_loads.add_argument(
        "-o", "--output", 
        type=str, 
        default="data_folder/loads_synthetic_data.csv", 
        help="Output CSV file path (default: data_folder/loads_synthetic_data.csv)"
        
    )
    parser_loads.add_argument(
        "-s", "--seed", 
        type=int, 
        default=42, 
        help="Random seed for reproducible results (default 42)"
    )

    # 3. Parse the arguments
    args_loads = parser_loads.parse_args()

    # 4. Generate and save the data
    data_loads = generate_loads(args_loads.num_rows, args_loads.seed)

    if data_loads:
        with open(args_loads.output, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=data_loads[0].keys())
            writer.writeheader()
            writer.writerows(data_loads)
        print(f"Successfully generated {args_loads.num_rows} rows in '{args_loads.output}'.")

    # 1. Initialize the parser
        parser_lanes = argparse.ArgumentParser(description="Generate synthetic Lanes data.")
    
        # 2. Add arguments
        parser_lanes.add_argument(
            "-n", "--num-rows", 
            type=int, 
            default=100, 
            help="Number of synthetic Lanes rows to generate (default: 100)"
        )
        parser_lanes.add_argument(
            "-o", "--output", 
            type=str, 
            default="data_folder/lanes_synthetic_data.csv", 
            help="Output CSV file path (default: data_folder/lanes_synthetic_data.csv)"
        )
        parser_lanes.add_argument(
            "-s", "--seed", 
            type=int, 
            default=42, 
            help="Random seed for reproducible results (default 42)"
        )
    
        # 3. Parse the arguments
        args_lanes = parser_lanes.parse_args()
    
        # 4. Generate and save the data
        data_lanes = generate_market_rates(args_lanes.num_rows, args_lanes.seed)
    
        if data_lanes:
            with open(args_lanes.output, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=data_lanes[0].keys())
                writer.writeheader()
                writer.writerows(data_lanes)
            print(f"Successfully generated {args_lanes.num_rows} rows in '{args_lanes.output}'.")
    # 1. Initialize the parser
        parser_term = argparse.ArgumentParser(description="Generate synthetic Terminal data.")
    
        # 2. Add arguments
        parser_term.add_argument(
            "-n", "--num-rows", 
            type=int, 
            default=100, 
            help="Number of synthetic Terminal rows to generate (default: 100)"
        )
        parser_term.add_argument(
            "-o", "--output", 
            type=str, 
            default="data_folder/terminal_synthetic_data.csv", 
            help="Output CSV file path (default: data_folder/terminal_synthetic_data.csv)"
        )
        parser_term.add_argument(
            "-s", "--seed", 
            type=int, 
            default=42, 
            help="Random seed for reproducible results (default 42)"
        )
    
        # 3. Parse the arguments
        args_term = parser_term.parse_args()
    
        # 4. Generate and save the data
        data_term = generate_capacity(args_term.num_rows, args_term.seed)
    
        if data_term:
            with open(args_term.output, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=data_term[0].keys())
                writer.writeheader()
                writer.writerows(data_term)
            print(f"Successfully generated {args_term.num_rows} rows in '{args_term.output}'.")

if __name__ == "__main__":
    main()       




