"""
Main report generator that combines data from MongoDB and MariaDB
"""
from datetime import datetime
from typing import Dict, List, Any
import pandas as pd
from tabulate import tabulate
from mongodb_queries import MongoDBQuery
from mariadb_queries import MariaDBQuery
from config import MongoDBConfig, MariaDBConfig


class ReportGenerator:
    """Generate reports combining MongoDB and MariaDB data"""
    
    def __init__(self):
        self.mongo = MongoDBQuery()
        self.mariadb = MariaDBQuery()
        self.report_data = {}
    
    def connect_databases(self) -> bool:
        """Connect to both databases"""
        mongo_ok = self.mongo.connect()
        mariadb_ok = self.mariadb.connect()
        return mongo_ok and mariadb_ok
    
    def disconnect_databases(self):
        """Disconnect from both databases"""
        self.mongo.disconnect()
        self.mariadb.disconnect()
    
    def generate_report(self) -> Dict[str, Any]:
        """
        Generate a combined report from both databases.
        This is a template - customize based on your actual data structure.
        """
        report = {
            'timestamp': datetime.now().isoformat(),
            'mongodb_data': {},
            'mariadb_data': {},
            'combined_summary': {}
        }
        
        # Example: Get MongoDB collections and sample data
        mongo_collections = self.mongo.get_collections()
        report['mongodb_data']['collections'] = mongo_collections
        
        # Get stats for each collection
        collection_stats = {}
        for collection_name in mongo_collections[:5]:  # Limit to first 5 collections
            stats = self.mongo.get_collection_stats(collection_name)
            collection_stats[collection_name] = stats
            
            # Get sample documents (limit to 3)
            sample_docs = self.mongo.query_collection(collection_name, limit=3)
            collection_stats[collection_name]['sample_documents'] = sample_docs
        
        report['mongodb_data']['collection_stats'] = collection_stats
        
        # Example: Get MariaDB tables and sample data
        mariadb_tables = self.mariadb.get_tables()
        report['mariadb_data']['tables'] = mariadb_tables
        
        # Get row counts and sample data for each table
        table_info = {}
        for table_name in mariadb_tables[:5]:  # Limit to first 5 tables
            count = self.mariadb.get_table_count(table_name)
            schema = self.mariadb.get_table_schema(table_name)
            
            # Get sample rows (limit to 3)
            sample_query = f"SELECT * FROM `{table_name}` LIMIT 3"
            sample_rows = self.mariadb.execute_query(sample_query)
            
            table_info[table_name] = {
                'row_count': count,
                'schema': schema,
                'sample_rows': sample_rows
            }
        
        report['mariadb_data']['table_info'] = table_info
        
        # Generate combined summary
        report['combined_summary'] = {
            'total_mongo_collections': len(mongo_collections),
            'total_mariadb_tables': len(mariadb_tables),
            'mongo_total_documents': sum(
                stats.get('count', 0) 
                for stats in collection_stats.values()
            ),
            'mariadb_total_rows': sum(
                info['row_count'] 
                for info in table_info.values()
            )
        }
        
        self.report_data = report
        return report
    
    def print_report(self):
        """Print a formatted report to console"""
        if not self.report_data:
            print("No report data available. Run generate_report() first.")
            return
        
        print("\n" + "="*80)
        print("COMBINED DATABASE REPORT")
        print("="*80)
        print(f"Generated: {self.report_data['timestamp']}\n")
        
        # MongoDB Section
        print("-"*80)
        print("MONGODB DATA")
        print("-"*80)
        collections = self.report_data['mongodb_data'].get('collections', [])
        print(f"Collections found: {len(collections)}")
        
        if collections:
            print("\nCollection Statistics:")
            stats_data = []
            for coll_name, stats in self.report_data['mongodb_data'].get('collection_stats', {}).items():
                stats_data.append([
                    coll_name,
                    stats.get('count', 0),
                    f"{stats.get('size', 0):,} bytes",
                    f"{stats.get('avgObjSize', 0):.2f} bytes"
                ])
            
            if stats_data:
                print(tabulate(
                    stats_data,
                    headers=['Collection', 'Documents', 'Size', 'Avg Doc Size'],
                    tablefmt='grid'
                ))
        
        # MariaDB Section
        print("\n" + "-"*80)
        print("MARIADB DATA")
        print("-"*80)
        tables = self.report_data['mariadb_data'].get('tables', [])
        print(f"Tables found: {len(tables)}")
        
        if tables:
            print("\nTable Statistics:")
            table_data = []
            for table_name, info in self.report_data['mariadb_data'].get('table_info', {}).items():
                table_data.append([
                    table_name,
                    info['row_count'],
                    len(info['schema'])
                ])
            
            if table_data:
                print(tabulate(
                    table_data,
                    headers=['Table', 'Rows', 'Columns'],
                    tablefmt='grid'
                ))
        
        # Combined Summary
        print("\n" + "-"*80)
        print("COMBINED SUMMARY")
        print("-"*80)
        summary = self.report_data['combined_summary']
        summary_data = [
            ['MongoDB Collections', summary.get('total_mongo_collections', 0)],
            ['MongoDB Total Documents', summary.get('mongo_total_documents', 0)],
            ['MariaDB Tables', summary.get('total_mariadb_tables', 0)],
            ['MariaDB Total Rows', summary.get('mariadb_total_rows', 0)]
        ]
        print(tabulate(summary_data, headers=['Metric', 'Value'], tablefmt='grid'))
        print("\n" + "="*80 + "\n")
    
    def save_report_to_file(self, filename: str = None, format: str = 'json'):
        """
        Save report to file
        
        Args:
            filename: Output filename (default: report_YYYYMMDD_HHMMSS.json)
            format: Output format ('json', 'csv', 'txt')
        """
        if not self.report_data:
            print("No report data available. Run generate_report() first.")
            return
        
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"report_{timestamp}.{format}"
        
        if format == 'json':
            import json
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.report_data, f, indent=2, default=str, ensure_ascii=False)
            print(f"✓ Report saved to {filename}")
        
        elif format == 'csv':
            # Save summary as CSV
            summary = self.report_data['combined_summary']
            df = pd.DataFrame([summary])
            df.to_csv(filename, index=False)
            print(f"✓ Summary saved to {filename}")
        
        elif format == 'txt':
            # Save as formatted text
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(f"Database Report\n")
                f.write(f"Generated: {self.report_data['timestamp']}\n\n")
                f.write(f"MongoDB Collections: {self.report_data['combined_summary'].get('total_mongo_collections', 0)}\n")
                f.write(f"MongoDB Documents: {self.report_data['combined_summary'].get('mongo_total_documents', 0)}\n")
                f.write(f"MariaDB Tables: {self.report_data['combined_summary'].get('total_mariadb_tables', 0)}\n")
                f.write(f"MariaDB Rows: {self.report_data['combined_summary'].get('mariadb_total_rows', 0)}\n")
            print(f"✓ Report saved to {filename}")


def main():
    """Main execution function"""
    print("Starting Report Generator...")
    
    generator = ReportGenerator()
    
    # Connect to databases
    if not generator.connect_databases():
        print("Failed to connect to one or more databases. Please check your configuration.")
        return
    
    try:
        # Generate report
        print("\nGenerating report...")
        generator.generate_report()
        
        # Print report to console
        generator.print_report()
        
        # Save report to file
        generator.save_report_to_file(format='json')
        generator.save_report_to_file(format='txt')
        
    except Exception as e:
        print(f"Error generating report: {e}")
        import traceback
        traceback.print_exception(type(e), e, e.__traceback__)
    
    finally:
        # Disconnect
        generator.disconnect_databases()


if __name__ == "__main__":
    main()
