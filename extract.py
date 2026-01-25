import requests
import logging

# Configure logging - This tracks what our code does
logging.basicConfig(
    filename='pipeline.log', 
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s'
)

API_URL = "https://jsonplaceholder.typicode.com/users"

def fetch_users():
    """
    Fetches user data from the JSONPlaceholder API.
    Returns a list of dictionaries (records) or an empty list on failure.
    """
    logging.info("Starting data extraction...")
    print("Connecting to API...")

    try:
        response = requests.get(API_URL, timeout=10)
        
        # Check if the request was successful (Status Code 200)
        response.raise_for_status()
        
        data = response.json()
        logging.info(f"Successfully extracted {len(data)} records.")
        print(f"Success! Fetched {len(data)} users.")
        return data

    except requests.exceptions.Timeout:
        logging.error("API Request timed out.")
        print("Error: The request timed out.")
    except requests.exceptions.ConnectionError:
        logging.error("Connection Error. Check internet.")
        print("Error: Connection failed.")
    except requests.exceptions.RequestException as e:
        logging.error(f"API Request failed: {e}")
        print(f"Error: {e}")

    return []

# Quick test if run directly
if __name__ == "__main__":
    users = fetch_users()
    import json
    # Print the first user nicely to see the structure
    if users:
        print(json.dumps(users[0], indent=2))


