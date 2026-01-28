import logging
from extract import fetch_users
from transform import process_data
from load import init_db, save_to_db, save_rejected
from analyze import generate_insights

# Ensure logging is consistent across the orchestration
logging.basicConfig(
    filename='pipeline.log', 
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def run_pipeline():
    logging.info("--- PIPELINE EXECUTION STARTED ---")
    print("🚀 Starting the ETL Pipeline...")

    # 1. Initialize / Reset Database
    print("Step 1: Initializing Database Schema...")
    init_db()

    # 2. Extraction
    print("Step 2: Extracting data from API...")
    raw_data = fetch_users()
    
    if not raw_data:
        logging.error("Pipeline aborted: No data extracted.")
        print("❌ Pipeline failed during extraction. Check pipeline.log.")
        return

    # 3. Transformation
    print("Step 3: Transforming and Validating data...")
    df_valid, df_rejected = process_data(raw_data)
    logging.info(f"Transformation complete. Valid: {len(df_valid)}, Rejected: {len(df_rejected)}")

    # 4. Loading
    print(f"Step 4: Loading {len(df_valid)} records to Database...")
    save_to_db(df_valid)
    
    if not df_rejected.empty:
        print(f"⚠️  Warning: {len(df_rejected)} records failed validation. See rejected_records.csv.")
        save_rejected(df_rejected)

    # 5. Analysis
    print("Step 5: Generating Business Intelligence Insights...")
    generate_insights()

    print("\n✅ Pipeline execution finished successfully!")
    logging.info("--- PIPELINE EXECUTION FINISHED ---")

if __name__ == "__main__":
    run_pipeline()