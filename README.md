# Largest Banks ETL Pipeline

## Project Overview

This project implements an Extract, Transform, Load (ETL) pipeline using Python, Pandas, and Microsoft SQL Server.

The pipeline extracts the world's largest banks by market capitalization from an archived Wikipedia page, transforms their market capitalization values into multiple currencies, and loads the processed data into a CSV file and SQL Server database.

The entire ETL workflow can be executed using a single command.

## Project Objectives

- Extract bank market capitalization data from Wikipedia.
- Transform USD market capitalization values into GBP, EUR, and INR.
- Save transformed data into a CSV file.
- Load processed records into Microsoft SQL Server.
- Implement reusable Python functions.
- Maintain execution logs and handle pipeline errors.
- Organize the project using a modular Python structure.

## Technologies Used

- Python 3.14.7
- Pandas
- Requests
- BeautifulSoup4
- lxml
- pyodbc
- Microsoft SQL Server
- SQL Server Management Studio (SSMS)
- Git and GitHub
- Jupyter Notebook

## ETL Workflow

### 1. Extract

Extracts the bank market capitalization table from an archived Wikipedia page using Requests, BeautifulSoup, and Pandas.

### 2. Transform

Reads currency exchange rates from a CSV file and converts USD market capitalization values into:

- GBP — British Pound
- EUR — Euro
- INR — Indian Rupee

### 3. Load

Loads the transformed data into two destinations:

- CSV file: `output/bank_market_cap.csv`
- SQL Server table: `dbo.Banks`

The SQL loading function replaces existing records before inserting the latest dataset to prevent duplicate records.

## Project Structure

```text
ETL_using_Python_with_SQL_Server/
│
├── input/
│   └── exchange_rate.csv
│
├── logs/
│   └── code_log.txt
│
├── notebooks/
│   └── banks_etl.ipynb
│
├── output/
│   └── bank_market_cap.csv
│
├── scripts/
│   ├── __init__.py
│   ├── etl_functions.py
│   └── run_pipeline.py
│
├── .venv/
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### 2. Navigate to the Project Directory

```bash
cd ETL_using_Python_with_SQL_Server
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows Git Bash:

```bash
source .venv/Scripts/activate
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## Database Configuration

This project uses Microsoft SQL Server.

Before executing the pipeline:

1. Install Microsoft SQL Server.
2. Ensure the required ODBC Driver is installed.
3. Create a database named `ETL_Database`.
4. Create the `dbo.Banks` table using the following SQL statement.

```sql
CREATE TABLE dbo.Banks
(
    [Rank] INT,
    [Bank name] NVARCHAR(255),
    [Market cap (US$ billion)] DECIMAL(18,2),
    [MC_GBP_Billion] DECIMAL(18,2),
    [MC_EUR_Billion] DECIMAL(18,2),
    [MC_INR_Billion] DECIMAL(18,2)
);
```

Update the SQL Server connection settings in `scripts/run_pipeline.py` according to your environment.

## How to Run the Pipeline

Make sure the virtual environment is activated and the terminal is in the project root directory.

Execute the following command:

```bash
python -m scripts.run_pipeline
```

The pipeline automatically performs extraction, transformation, and loading into CSV and SQL Server.

## Logging and Error Handling

The project maintains execution logs in:

```text
logs/code_log.txt
```

The logging system records:

- ETL pipeline start.
- Data extraction completion.
- Data transformation completion.
- CSV loading completion.
- SQL Server loading completion.
- Pipeline success or failure.

Error handling is implemented to roll back uncommitted SQL Server changes if database loading fails.

## Output

The pipeline processes 10 bank records and generates the following output:

- A transformed CSV file containing bank market capitalization values in multiple currencies.
- A SQL Server table containing the transformed bank records.

## Project Status

**Completed and successfully tested.**

The complete ETL pipeline has been executed and verified using Python, CSV output, and Microsoft SQL Server.

## Future Improvements

- Automate scheduled ETL execution.
- Implement retry mechanisms for failed HTTP requests.
- Add data validation and quality checks.
- Introduce configuration management using environment variables.
- Implement incremental data loading.
- Explore workflow orchestration using Apache Airflow.