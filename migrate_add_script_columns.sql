-- ============================================================================
-- Database Migration Script: Add Script Execution Columns
-- ============================================================================
-- 
-- PURPOSE:
--   Adds script execution tracking columns to existing webhook_events table
-- 
-- WHEN TO USE:
--   - If you have an existing webhook_events table without script columns
--   - After upgrading from an older version
--   - When migrating from the old project to this new project
--
-- HOW TO RUN:
--   Option 1: Using MySQL command line
--     mysql -u root -p git_webhooks < migrate_add_script_columns.sql
--
--   Option 2: Using MySQL Workbench or phpMyAdmin
--     Copy and paste this entire script and execute it
--
--   Option 3: Using Python (Recommended)
--     python migrate_database.py
--
-- SAFETY:
--   This script is safe to run multiple times. It checks if columns exist
--   before adding them, so it won't create duplicates.
--
-- COLUMNS ADDED:
--   1. script_output (LONGTEXT) - Full script execution output
--   2. script_status (VARCHAR(20)) - Status: success, failed, error, timeout
--   3. script_execution_time (DECIMAL(10,2)) - Execution time in seconds
--   4. script_name (VARCHAR(200)) - Script file name/path
--
-- ============================================================================

USE git_webhooks;

-- Check and add script_output column
SET @col_exists = (SELECT COUNT(*) FROM INFORMATION_SCHEMA.COLUMNS 
                   WHERE TABLE_SCHEMA = 'git_webhooks' 
                   AND TABLE_NAME = 'webhook_events' 
                   AND COLUMN_NAME = 'script_output');

SET @sql = IF(@col_exists = 0,
    'ALTER TABLE webhook_events ADD COLUMN script_output LONGTEXT NULL COMMENT ''Output from script execution triggered by webhook event'' AFTER timestamp',
    'SELECT ''Column script_output already exists'' AS message');

PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

-- Check and add script_status column
SET @col_exists = (SELECT COUNT(*) FROM INFORMATION_SCHEMA.COLUMNS 
                   WHERE TABLE_SCHEMA = 'git_webhooks' 
                   AND TABLE_NAME = 'webhook_events' 
                   AND COLUMN_NAME = 'script_status');

SET @sql = IF(@col_exists = 0,
    'ALTER TABLE webhook_events ADD COLUMN script_status VARCHAR(20) NULL DEFAULT NULL COMMENT ''Status: success, failed, error, timeout'' AFTER script_output',
    'SELECT ''Column script_status already exists'' AS message');

PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

-- Check and add script_execution_time column
SET @col_exists = (SELECT COUNT(*) FROM INFORMATION_SCHEMA.COLUMNS 
                   WHERE TABLE_SCHEMA = 'git_webhooks' 
                   AND TABLE_NAME = 'webhook_events' 
                   AND COLUMN_NAME = 'script_execution_time');

SET @sql = IF(@col_exists = 0,
    'ALTER TABLE webhook_events ADD COLUMN script_execution_time DECIMAL(10, 2) NULL COMMENT ''Script execution time in seconds'' AFTER script_status',
    'SELECT ''Column script_execution_time already exists'' AS message');

PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

-- Check and add script_name column
SET @col_exists = (SELECT COUNT(*) FROM INFORMATION_SCHEMA.COLUMNS 
                   WHERE TABLE_SCHEMA = 'git_webhooks' 
                   AND TABLE_NAME = 'webhook_events' 
                   AND COLUMN_NAME = 'script_name');

SET @sql = IF(@col_exists = 0,
    'ALTER TABLE webhook_events ADD COLUMN script_name VARCHAR(200) NULL COMMENT ''Name/path of the script that was executed'' AFTER script_execution_time',
    'SELECT ''Column script_name already exists'' AS message');

PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

SELECT 'Migration completed successfully!' AS status;

