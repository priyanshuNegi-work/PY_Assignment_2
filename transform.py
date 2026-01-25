import pandas as pd
import logging
import re

logging.basicConfig(filename='pipeline.log', level=logging.INFO)

def get_geo_zone(lat):
    try:
        lat = float(lat)
        if lat < -60 or lat > 60: return "Polar/Remote"
        return "Standard"
    except: return "Unknown"

def categorize_premises(suite):
    """
    Determines if address is Residential or Commercial.
    """
    if "Apt" in suite:
        return "Residential"
    elif "Suite" in suite:
        return "Commercial"
    return "Unknown"


def calculate_timezone(lng):
    """
    Estimates GMT offset based on Longitude.
    Earth rotates 15 degrees per hour.
    """
    try:
        lng = float(lng)
        offset = round(lng / 15)
        if offset > 0:
            return f"GMT+{offset}"
        elif offset < 0:
            return f"GMT{offset}"
        return "GMT+0"
    except:
        return "Unknown"

def flatten_user(user):
    # ... (Existing extractions)
    lat = user.get("address", {}).get("geo", {}).get("lat")
    lng = user.get("address", {}).get("geo", {}).get("lng")
    suite = user.get("address", {}).get("suite", "")
    
    return {
        "id": user.get("id"),
        "name": user.get("name"),
        "email": user.get("email"),
        "city": user.get("address", {}).get("city"),
        "zipcode": user.get("address", {}).get("zipcode"),
        "lat": lat,
        "lng": lng,
        "zone": get_geo_zone(lat),
        "premises_type": categorize_premises(suite),
        "timezone": calculate_timezone(lng),  # <--- NEW FIELD
        "company_name": user.get("company", {}).get("name"),
        "company_bs": user.get("company", {}).get("bs")
    }



def validate_user(row, existing_ids):
    # (Same validation logic as before)
    if row['id'] in existing_ids: return False, "Duplicate User ID"
    if not row['email'] or "@" not in row['email']: return False, "Invalid Email"
    if not row['city']: return False, "Missing City"
    clean_zip = re.sub(r'\D', '', str(row['zipcode'])) if row['zipcode'] else ""
    if len(clean_zip) < 5: return False, f"Zipcode too short ({row['zipcode']})"
    return True, "Valid"

def process_data(raw_data):
    # (Same processing logic as before)
    valid_rows = []
    rejected_rows = []
    seen_ids = set()

    for user in raw_data:
        flat_user = flatten_user(user)
        is_valid, reason = validate_user(flat_user, seen_ids)
        if is_valid:
            valid_rows.append(flat_user)
            seen_ids.add(flat_user['id'])
        else:
            flat_user['reason'] = reason
            rejected_rows.append(flat_user)

    return pd.DataFrame(valid_rows), pd.DataFrame(rejected_rows)


