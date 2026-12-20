
# Import Path to manage project file paths.
from pathlib import Path

# Import pyodbc to connect to SQL Server.
import pyodbc

# Import reusable ETL functions.
from scripts.etl_functions import (
    log_progress,
    extract,
    transform,
    load_to_csv,
    load_to_sql
)


# Define the project root directory.
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Define the source website URL.
URL = (
    'https://web.archive.org/web/20230908091635/'
    'https://en.wikipedia.org/wiki/List_of_largest_banks'
)

# Define the required table heading.
TABLE_ATTRIBUTES = 'By market capitalization'

# Define the exchange rate CSV file path.
CSV_PATH = PROJECT_ROOT / 'input' / 'exchange_rate.csv'

# Define the output CSV file path.
OUTPUT_PATH = PROJECT_ROOT / 'output' / 'bank_market_cap.csv'

# Define the SQL Server table name.
TABLE_NAME = 'dbo.Banks'

# Define the SQL Server connection string.
CONNECTION_STRING = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=FC;"
    "DATABASE=ETL_Database;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

# Define the main function to execute the complete ETL pipeline.
def run_etl():

    # Record the start of the ETL pipeline.
    log_progress("ETL pipeline started")

    try:
        # Extract bank data from the source website.
        df = extract(URL, TABLE_ATTRIBUTES)

        # Transform the extracted data using exchange rates.
        df = transform(df, CSV_PATH)

        # Save the transformed data into a CSV file.
        load_to_csv(df, OUTPUT_PATH)

        # Establish a connection to SQL Server.
        connection = pyodbc.connect(CONNECTION_STRING)

        try:
            # Load transformed data into SQL Server.
            load_to_sql(df, connection, TABLE_NAME)

        finally:
            # Close the SQL Server connection.
            connection.close()

        # Record successful completion of the ETL pipeline.
        log_progress("ETL pipeline completed successfully")

        # Display a success message.
        print("ETL pipeline executed successfully!")

    except Exception as error:
        # Record the error in the project log.
        log_progress(f"ETL pipeline failed: {error}")

        # Display the error message.
        print(f"ETL pipeline failed: {error}")

        # Raise the error again for proper error reporting.
        raise


# Execute the ETL pipeline when this script runs directly.
if __name__ == "__main__":

    # Run the complete ETL pipeline.
    run_etl()
