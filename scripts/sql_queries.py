# Import pyodbc to connect Python with SQL Server.
import pyodbc


# Define the SQL Server connection string.
CONNECTION_STRING = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=FC;"
    "DATABASE=ETL_Database;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

# Establish a connection to SQL Server.
connection = pyodbc.connect(CONNECTION_STRING)

# Display a confirmation message.
print("Connected to SQL Server successfully!")

# Create a cursor to execute SQL queries.
cursor = connection.cursor()

# Execute a SQL query to retrieve all records from the Banks table.
cursor.execute("SELECT * FROM dbo.Banks")

# Fetch all records returned by the SQL query.
rows = cursor.fetchall()

# Display the retrieved records.
for row in rows:
    print(row)

# Execute a SQL query to calculate the average GBP market capitalization.
cursor.execute(
    "SELECT AVG(MC_GBP_Billion) FROM dbo.Banks"
)

# Fetch the average value returned by SQL Server.
average_market_cap = cursor.fetchone()

# Display the average market capitalization.
print("Average Market Cap (GBP Billion):", average_market_cap[0])