import json  # Import json module to read and write JSON files
import os    # Import os module to check whether a file exists

File = '09_inventory_management/products.json'  # Store the JSON file path


def load_data():
    # Check whether the JSON file exists
    if not os.path.exists(File):
        return []  # If file does not exist, return an empty list

    # Open the JSON file in read mode
    with open(File, 'r') as f:
        try:
            return json.load(f)  # Read JSON data and convert it into Python data
        except:
            return []  # If an error occurs, return an empty list


def save_data(data):
    # Open the JSON file in write mode
    with open(File, 'w') as f:
        # Convert Python data into JSON format and save it
        # indent=4 makes the JSON file properly formatted and readable
        json.dump(data, f, indent=4)