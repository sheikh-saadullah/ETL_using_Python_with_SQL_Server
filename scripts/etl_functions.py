
# Import the datetime module to record timestamps.
from datetime import datetime

# Import StringIO to read HTML table data.
from io import StringIO

# Import required libraries for web scraping and data processing.
import requests
from bs4 import BeautifulSoup
import pandas as pd

# Import pyodbc to connect and interact with SQL Server.
import pyodbc

# Import Path to construct reliable project file paths.
from pathlib import Path


# Define a reusable function to record project progress.
def log_progress(message):

    # Get the current date and time.
    current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    # Create a timestamped log entry.
    log_entry = f'{current_time} : {message}\n'

    # Define the project root directory.
    project_root = Path(__file__).resolve().parent.parent

    # Define the log file path.
    log_file = project_root / 'logs' / 'code_log.txt'

    # Append the log entry to the log file.
    with open(log_file, 'a', encoding='utf-8') as file:

        # Write the log entry.
        file.write(log_entry)


# Define a function to extract bank data from Wikipedia.
def extract(url, table_attributes):

    # Fetch the webpage content.
    page = requests.get(url).text

    # Parse the HTML content.
    soup = BeautifulSoup(page, 'html.parser')

    # Locate the required bank market capitalization table.
    table = soup.find(
        'span',
        string=table_attributes
    ).find_next('table')

    # Convert the HTML table into a Pandas DataFrame.
    df = pd.read_html(StringIO(str(table)))[0]

    # Log the extraction progress.
    log_progress(
        'Data extraction complete. Initiating Transformation process'
    )

    # Return the extracted DataFrame.
    return df


# Define a function to transform market capitalization values.
def transform(df, csv_path):

    # Read exchange rates from the CSV file.
    df_exchange_rate = pd.read_csv(
        csv_path,
        index_col=0
    ).to_dict()['Rate']

    # Convert USD market capitalization into GBP.
    df['MC_GBP_Billion'] = round(
        df['Market cap (US$ billion)'] * df_exchange_rate['GBP'], 2
    )

    # Convert USD market capitalization into EUR.
    df['MC_EUR_Billion'] = round(
        df['Market cap (US$ billion)'] * df_exchange_rate['EUR'], 2
    )

    # Convert USD market capitalization into INR.
    df['MC_INR_Billion'] = round(
        df['Market cap (US$ billion)'] * df_exchange_rate['INR'], 2
    )

    # Log the transformation progress.
    log_progress(
        'Data transformation complete. Initiating Loading process'
    )

    # Return the transformed DataFrame.
    return df


# Define a function to save transformed data into a CSV file.
def load_to_csv(df, output_path):

    # Save the DataFrame as a CSV file without the index.
    df.to_csv(output_path, index=False)

    # Log the CSV loading progress.
    log_progress('Data saved to CSV file.')

# Define a function to load transformed data into SQL Server.
def load_to_sql(df, connection, table_name):

    # Create a cursor to execute SQL commands.
    cursor = connection.cursor()

    try:
        # Remove existing records to prevent duplicates.
        cursor.execute(f"DELETE FROM {table_name}")

        # Define the SQL INSERT statement.
        insert_query = f"""
            INSERT INTO {table_name}
            ([Rank], [Bank name], [Market cap (US$ billion)],
             [MC_GBP_Billion], [MC_EUR_Billion], [MC_INR_Billion])
            VALUES (?, ?, ?, ?, ?, ?)
        """

        # Insert all DataFrame records into SQL Server.
        cursor.executemany(
            insert_query,
            list(df.itertuples(index=False, name=None))
        )

        # Commit all changes to SQL Server.
        connection.commit()

        # Log successful SQL Server loading.
        log_progress('Data loaded into SQL Server.')

    except Exception:
        # Roll back changes if loading fails.
        connection.rollback()
        raise

    finally:
        # Close the cursor.
        cursor.close()
