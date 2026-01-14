# MongoDB & MariaDB Report Generator

A Python application that generates combined reports from both MongoDB (document database) and MariaDB (SQL database) running on your Fedora 36 laptop.

## Features

- Connects to both MongoDB and MariaDB databases
- Queries and aggregates data from both sources
- Generates formatted reports (console, JSON, CSV, TXT)
- Configurable via environment variables or direct configuration
- Sample data extraction for analysis

## Prerequisites

- Python 3.7 or higher
- MongoDB running on your Fedora 36 laptop
- MariaDB running on your Fedora 36 laptop
- Network access to both databases (if running remotely)

## Installation

1. **Clone or navigate to this directory**

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

   Or if you prefer using a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Configure database connections:**

   Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

   Edit `.env` with your actual database credentials:
   ```env
   MONGODB_HOST=localhost
   MONGODB_PORT=27017
   MONGODB_DATABASE=your_actual_db_name
   MONGODB_USERNAME=your_username  # Optional if no auth
   MONGODB_PASSWORD=your_password  # Optional if no auth
   
   MARIADB_HOST=localhost
   MARIADB_PORT=3306
   MARIADB_DATABASE=your_actual_db_name
   MARIADB_USERNAME=root
   MARIADB_PASSWORD=your_password
   ```

   **Note:** If your databases don't require authentication, you can leave username/password empty or remove those lines.

## Usage

### Basic Usage

Run the report generator:
```bash
python report_generator.py
```

This will:
- Connect to both databases
- Query collections/tables
- Generate a formatted report in the console
- Save reports as JSON and TXT files

### Customizing Queries

The `report_generator.py` file contains example queries. You can customize them based on your actual data:

1. **MongoDB Queries:** Edit the `generate_report()` method in `report_generator.py`
   ```python
   # Example: Query specific collection with filter
   users = self.mongo.query_collection('users', filter_query={'status': 'active'})
   ```

2. **MariaDB Queries:** Add custom SQL queries
   ```python
   # Example: Custom SQL query
   results = self.mariadb.execute_query(
       "SELECT * FROM orders WHERE status = %s",
       ('completed',)
   )
   ```

### Programmatic Usage

You can also use the modules programmatically:

```python
from mongodb_queries import MongoDBQuery
from mariadb_queries import MariaDBQuery
from report_generator import ReportGenerator

# Create generator
generator = ReportGenerator()

# Connect
if generator.connect_databases():
    # Generate report
    report = generator.generate_report()
    
    # Print to console
    generator.print_report()
    
    # Save to file
    generator.save_report_to_file('my_report.json', format='json')
    
    # Disconnect
    generator.disconnect_databases()
```

## Project Structure

```
.
├── config.py              # Database configuration
├── mongodb_queries.py     # MongoDB query functions
├── mariadb_queries.py     # MariaDB query functions
├── report_generator.py    # Main report generator
├── requirements.txt       # Python dependencies
├── .env.example          # Example environment variables
└── README.md             # This file
```

## Database Connection Notes

### MongoDB
- Default port: 27017
- If authentication is disabled, leave username/password empty
- Connection string format: `mongodb://host:port/database`

### MariaDB
- Default port: 3306
- Uses PyMySQL for connections
- Supports parameterized queries for security

## Troubleshooting

1. **Connection Errors:**
   - Verify databases are running: `systemctl status mongod` and `systemctl status mariadb`
   - Check firewall settings if connecting remotely
   - Verify credentials in `.env` file

2. **Import Errors:**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`
   - Check Python version: `python --version` (should be 3.7+)

3. **Permission Errors:**
   - Ensure database users have appropriate read permissions
   - Check file write permissions for report output

## Next Steps

Customize the report generation based on your specific needs:
- Add data joins between MongoDB and MariaDB data
- Create specific business logic queries
- Add data visualization (matplotlib, plotly)
- Schedule automated reports (cron, schedule library)
- Add email notifications for reports

## License

This is a sample project for learning purposes.
