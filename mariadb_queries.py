"""
MariaDB query module for retrieving SQL data
"""
import pymysql
from config import MariaDBConfig
from typing import List, Dict, Any, Optional


class MariaDBQuery:
    """Handle MariaDB/MySQL queries"""
    
    def __init__(self, config: MariaDBConfig = None):
        self.config = config or MariaDBConfig()
        self.connection = None
    
    def connect(self):
        """Establish connection to MariaDB"""
        try:
            self.connection = pymysql.connect(**self.config.get_connection_params())
            print(f"✓ Connected to MariaDB: {self.config.database}")
            return True
        except Exception as e:
            print(f"✗ MariaDB connection error: {e}")
            return False
    
    def disconnect(self):
        """Close MariaDB connection"""
        if self.connection:
            self.connection.close()
            print("✓ MariaDB connection closed")
    
    def execute_query(self, query: str, params: tuple = None) -> List[Dict[str, Any]]:
        """
        Execute a SELECT query and return results as list of dictionaries
        
        Args:
            query: SQL SELECT query
            params: Query parameters for parameterized queries
        
        Returns:
            List of dictionaries, each representing a row
        """
        if not self.connection:
            return []
        
        try:
            with self.connection.cursor(pymysql.cursors.DictCursor) as cursor:
                cursor.execute(query, params)
                return cursor.fetchall()
        except Exception as e:
            print(f"✗ Query execution error: {e}")
            return []
    
    def get_tables(self) -> List[str]:
        """Get list of all tables in the database"""
        query = "SHOW TABLES"
        results = self.execute_query(query)
        # Extract table names from results
        table_key = f"Tables_in_{self.config.database}"
        return [row[table_key] for row in results if table_key in row]
    
    def get_table_schema(self, table_name: str) -> List[Dict[str, Any]]:
        """Get schema information for a table"""
        query = f"DESCRIBE `{table_name}`"
        return self.execute_query(query)
    
    def get_table_count(self, table_name: str) -> int:
        """Get row count for a table"""
        query = f"SELECT COUNT(*) as count FROM `{table_name}`"
        results = self.execute_query(query)
        return results[0]['count'] if results else 0
