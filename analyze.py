import sqlite3
import pandas as pd
import math

DB_NAME = "user_data.db"

def run_query(query, title):
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query(query, conn)
    conn.close()
    print(f"\n--- {title} ---")
    print(df)
    return df

def haversine(lat1, lon1, lat2, lon2):
    # (Same distance math as before)
    R = 6371
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2) * math.sin(dlambda/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c

def find_neighbors():
    # (Same neighbor finding logic)
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT id, name, lat, lng FROM users WHERE lat IS NOT NULL", conn)
    conn.close()
    print("\n--- Route Optimization (Closest Neighbors) ---")
    distances = []
    for i in range(len(df)):
        for j in range(i + 1, len(df)):
            user_a = df.iloc[i]
            user_b = df.iloc[j]
            dist = haversine(user_a['lat'], user_a['lng'], user_b['lat'], user_b['lng'])
            if dist < 2000:
                distances.append({"User A": user_a['name'], "User B": user_b['name'], "Distance (km)": round(dist, 2)})
    results = pd.DataFrame(distances).sort_values(by="Distance (km)")
    print(results if not results.empty else "No neighbors found.")

def generate_insights():
    print("Generating COMPLETE 360° BUSINESS INTELLIGENCE...")

    # 1. Corporate Grouping
    run_query("""
        SELECT substr(company_name, 1, instr(company_name, '-') - 1) as brand, COUNT(*) as count, GROUP_CONCAT(company_name, ', ') as subs
        FROM users WHERE company_name LIKE '%-%' GROUP BY brand ORDER BY count DESC
    """, "Corporate Structure (Key Accounts)")

    # 2. Logistics Zones (Long-Haul)
    run_query("SELECT zone, COUNT(*) as count FROM users GROUP BY zone", "Long-Haul Logistics Zones")
    
    # 3. Premises Type (Last-Mile) - NEW
    run_query("""
        SELECT premises_type, COUNT(*) as count, 
        CASE WHEN premises_type = 'Commercial' THEN '9 AM - 5 PM' ELSE 'After 6 PM' END as recommended_slot
        FROM users GROUP BY premises_type
    """, "Last-Mile Delivery Optimization")
    
    # 4. Neighbors
    find_neighbors()

    # 5. Industry Vertical Analysis (NEW)
    # We look for keywords in the 'company_bs' field to guess the industry.
    query_industry = """
        SELECT 
            CASE 
                WHEN company_bs LIKE '%e-tailer%' THEN 'E-Commerce'
                WHEN company_bs LIKE '%applications%' OR company_bs LIKE '%web%' THEN 'Software Dev'
                WHEN company_bs LIKE '%supply-chains%' THEN 'Logistics'
                ELSE 'General Services'
            END as Industry_Vertical,
            COUNT(*) as Company_Count,
            GROUP_CONCAT(company_name, ', ') as Examples
        FROM users
        GROUP BY Industry_Vertical
        ORDER BY Company_Count DESC
    """
    run_query(query_industry, "Industry Vertical Classification")

    # 6. Global Support Staffing (Timezone Clusters)
    query_timezones = """
        SELECT 
            timezone, 
            COUNT(*) as user_count,
            GROUP_CONCAT(city, ', ') as cities
        FROM users 
        GROUP BY timezone 
        ORDER BY user_count DESC
    """
    run_query(query_timezones, "Support Shift Planning (Timezone Clusters)")

if __name__ == "__main__":
    generate_insights()

