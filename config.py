"""
Database configuration module.
Supports both environment variables and direct configuration.
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()


class MongoDBConfig:
    """MongoDB connection configuration"""
    def __init__(self):
        self.host = os.getenv('MONGODB_HOST', 'vortex')
        self.port = int(os.getenv('MONGODB_PORT', 27017))
        self.database = os.getenv('MONGODB_DATABASE', 'Raven-1')
        self.username = os.getenv('MONGODB_USERNAME', None)
        self.password = os.getenv('MONGODB_PASSWORD', None)
        self.auth_source = os.getenv('MONGODB_AUTH_SOURCE', 'admin')
    
    def get_connection_string(self):
        """Generate MongoDB connection string"""
        if self.username and self.password:
            return f"mongodb://{self.username}:{self.password}@{self.host}:{self.port}/{self.database}?authSource={self.auth_source}"
        return f"mongodb://{self.host}:{self.port}/{self.database}"


class MariaDBConfig:
    """MariaDB/MySQL connection configuration"""
    def __init__(self):
        self.host = os.getenv('MARIADB_HOST', 'vortex')
        self.port = int(os.getenv('MARIADB_PORT', 3306))
        self.database = os.getenv('MARIADB_DATABASE', 'raven_1')
        self.username = os.getenv('MARIADB_USERNAME', 'bambam')   
        self.password = os.getenv('MARIADB_PASSWORD', 'bambam')
        self.charset = os.getenv('MARIADB_CHARSET', 'utf8mb4')
    
    def get_connection_params(self):
        """Get connection parameters as dictionary"""
        return {
            'host': self.host,
            'port': self.port,
            'database': self.database,
            'user': self.username,
            'password': self.password,
            'charset': self.charset
        }

