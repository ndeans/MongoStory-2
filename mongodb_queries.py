"""
MongoDB query module for retrieving document data
"""
from pymongo import MongoClient
from config import MongoDBConfig
from typing import List, Dict, Any


class MongoDBQuery:
    """Handle MongoDB queries"""
    
    def __init__(self, config: MongoDBConfig = None):
        self.config = config or MongoDBConfig()
        self.client = None
        self.db = None
    
    def connect(self):
        """Establish connection to MongoDB"""
        try:
            connection_string = self.config.get_connection_string()
            self.client = MongoClient(connection_string)
            self.db = self.client[self.config.database]
            # Test connection
            self.client.admin.command('ping')
            print(f"✓ Connected to MongoDB: {self.config.database}")
            return True
        except Exception as e:
            print(f"✗ MongoDB connection error: {e}")
            return False
    
    def disconnect(self):
        """Close MongoDB connection"""
        if self.client:
            self.client.close()
            print("✓ MongoDB connection closed")
    
    def get_collections(self) -> List[str]:
        """Get list of all collections in the database"""
        if not self.db:
            return []
        return self.db.list_collection_names()
    
    def query_collection(self, collection_name: str, filter_query: Dict = None, 
                        limit: int = None, projection: Dict = None) -> List[Dict]:
        """
        Query a MongoDB collection
        
        Args:
            collection_name: Name of the collection to query
            filter_query: MongoDB filter query (e.g., {'status': 'active'})
            limit: Maximum number of documents to return
            projection: Fields to include/exclude (e.g., {'_id': 0, 'name': 1})
        
        Returns:
            List of documents
        """
        if not self.db:
            return []
        
        collection = self.db[collection_name]
        query = filter_query or {}
        cursor = collection.find(query, projection)
        
        if limit:
            cursor = cursor.limit(limit)
        
        return list(cursor)
    
    def aggregate(self, collection_name: str, pipeline: List[Dict]) -> List[Dict]:
        """
        Run aggregation pipeline on a collection
        
        Args:
            collection_name: Name of the collection
            pipeline: MongoDB aggregation pipeline
        
        Returns:
            Aggregation results
        """
        if not self.db:
            return []
        
        collection = self.db[collection_name]
        return list(collection.aggregate(pipeline))
    
    def get_collection_stats(self, collection_name: str) -> Dict[str, Any]:
        """Get statistics about a collection"""
        if not self.db:
            return {}
        
        collection = self.db[collection_name]
        stats = self.db.command('collStats', collection_name)
        return {
            'count': stats.get('count', 0),
            'size': stats.get('size', 0),
            'avgObjSize': stats.get('avgObjSize', 0)
        }
