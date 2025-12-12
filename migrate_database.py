"""
Database Migration Script
Adds script execution columns to webhook_events table if they don't exist

================================================================================
HOW TO RUN MIGRATION:
================================================================================

Option 1: Run Python script (Recommended)
    python migrate_database.py

Option 2: Run SQL script directly
    mysql -u root -p git_webhooks < migrate_add_script_columns.sql

================================================================================
WHAT THIS MIGRATION DOES:
================================================================================

This script adds the following columns to the webhook_events table:
1. script_output (LONGTEXT) - Stores script execution output
2. script_status (VARCHAR(20)) - Status: success, failed, error, timeout
3. script_execution_time (DECIMAL(10,2)) - Execution time in seconds
4. script_name (VARCHAR(200)) - Name/path of the executed script

The migration is safe to run multiple times - it will skip columns that already exist.

================================================================================
WHEN TO RUN:
================================================================================

- If you have an existing webhook_events table without script execution columns
- After upgrading from an older version of the application
- When setting up the application on a new server with existing database

If you're creating a fresh database, use create_mysql_db.py instead, which
already includes these columns.

================================================================================
"""

import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

load_dotenv()

# Database configuration
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'database': os.getenv('DB_NAME', 'git_webhooks'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', 'zeenalbca'),
    'port': int(os.getenv('DB_PORT', 3306))
}

def check_column_exists(cursor, table_name, column_name):
    """Check if a column exists in a table"""
    try:
        cursor.execute(f"""
            SELECT COUNT(*) 
            FROM INFORMATION_SCHEMA.COLUMNS 
            WHERE TABLE_SCHEMA = %s 
            AND TABLE_NAME = %s 
            AND COLUMN_NAME = %s
        """, (DB_CONFIG['database'], table_name, column_name))
        result = cursor.fetchone()
        return result[0] > 0
    except Error as e:
        print(f"Error checking column {column_name}: {e}")
        return False

def migrate_database():
    """Migrate database to add script execution columns"""
    print("=" * 60)
    print("Database Migration: Adding Script Execution Columns")
    print("=" * 60)
    print()
    
    try:
        # Connect to database
        print(f"Connecting to database: {DB_CONFIG['database']}@{DB_CONFIG['host']}")
        connection = mysql.connector.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        print("[OK] Database connection successful!")
        print()
        
        # Check if webhook_events table exists
        cursor.execute(f"SHOW TABLES LIKE 'webhook_events'")
        if not cursor.fetchone():
            print("[ERROR] webhook_events table does not exist!")
            print("   Please run create_mysql_db.py first to create the database and tables.")
            cursor.close()
            connection.close()
            return False
        
        print("[OK] webhook_events table exists")
        print()
        
        # Columns to add
        columns_to_add = [
            {
                'name': 'script_output',
                'definition': "LONGTEXT NULL COMMENT 'Output from script execution triggered by webhook event'",
                'after': 'timestamp'
            },
            {
                'name': 'script_status',
                'definition': "VARCHAR(20) NULL DEFAULT NULL COMMENT 'Status: success, failed, error, timeout'",
                'after': 'script_output'
            },
            {
                'name': 'script_execution_time',
                'definition': "DECIMAL(10, 2) NULL COMMENT 'Script execution time in seconds'",
                'after': 'script_status'
            },
            {
                'name': 'script_name',
                'definition': "VARCHAR(200) NULL COMMENT 'Name/path of the script that was executed'",
                'after': 'script_execution_time'
            }
        ]
        
        print("Checking existing columns...")
        print("-" * 60)
        
        added_count = 0
        skipped_count = 0
        
        for col in columns_to_add:
            column_name = col['name']
            column_def = col['definition']
            after_column = col['after']
            
            if check_column_exists(cursor, 'webhook_events', column_name):
                print(f"[SKIP] Column '{column_name}' already exists - skipping")
                skipped_count += 1
            else:
                try:
                    # Add column
                    alter_query = f"""
                        ALTER TABLE webhook_events 
                        ADD COLUMN {column_name} {column_def} 
                        AFTER {after_column}
                    """
                    cursor.execute(alter_query)
                    print(f"[OK] Added column '{column_name}'")
                    added_count += 1
                except Error as e:
                    print(f"[ERROR] Error adding column '{column_name}': {e}")
        
        print("-" * 60)
        print()
        
        # Commit changes
        connection.commit()
        
        # Summary
        print("=" * 60)
        print("Migration Summary")
        print("=" * 60)
        print(f"[OK] Columns added: {added_count}")
        print(f"[SKIP] Columns skipped (already exist): {skipped_count}")
        print(f"[INFO] Total columns checked: {len(columns_to_add)}")
        print()
        
        if added_count > 0:
            print("[OK] Migration completed successfully!")
            print("   The webhook_events table now supports script execution tracking.")
        else:
            print("[OK] Database is already up to date!")
            print("   All script execution columns already exist.")
        
        print()
        print("=" * 60)
        
        cursor.close()
        connection.close()
        return True
        
    except Error as e:
        print(f"[ERROR] Database error: {e}")
        print()
        print("Troubleshooting:")
        print("1. Check database credentials in db_config.py")
        print("2. Ensure MySQL server is running")
        print("3. Verify database 'git_webhooks' exists")
        print("4. Check user permissions")
        return False
    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}")
        return False

if __name__ == '__main__':
    print()
    success = migrate_database()
    print()
    
    if success:
        print("Next steps:")
        print("1. Run the Flask application: python app.py")
        print("2. Test webhook endpoints in Postman")
        print("3. Check /webhook-events endpoint to see saved data")
        print()
    else:
        print("Migration failed. Please fix the errors above and try again.")
        print()

