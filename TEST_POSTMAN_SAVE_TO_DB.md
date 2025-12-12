# Test Postman - Save Data to Database

## ✅ Quick Test to Verify Database Saving

### Step 1: Send POST Request to Save Data

**URL:**
```
POST http://localhost:5000/webhook-test/main?script_path=C:\Users\Zeenal Bhalodiya\OneDrive\Desktop\Morphsync\git-webhooks\test_script.bat
```

**Headers:**
```
Content-Type: application/json
X-GitHub-Event: push
```

**Body (JSON):**
```json
{
  "repository": {
    "name": "test-repo",
    "html_url": "https://github.com/user/test-repo",
    "clone_url": "https://github.com/user/test-repo.git"
  },
  "ref": "refs/heads/main",
  "head_commit": {
    "message": "Test commit - Save to database",
    "id": "abc123def456",
    "author": {
      "name": "Test User",
      "email": "test@example.com"
    },
    "timestamp": "2025-12-11T11:24:54Z"
  },
  "commits": [
    {
      "message": "Test commit - Save to database",
      "id": "abc123def456",
      "author": {
        "name": "Test User",
        "email": "test@example.com"
      },
      "timestamp": "2025-12-11T11:24:54Z"
    }
  ]
}
```

### Step 2: Check if Data is Saved

**URL:**
```
GET http://localhost:5000/webhook-events
```

**Expected Response:**
You should see your event in the response with:
- `id`: Auto-generated ID
- `project_name`: Project name
- `repository_name`: "test-repo"
- `branch`: "main"
- `commit_message`: "Test commit - Save to database"
- `script_output`: Array of script output lines
- `script_status`: "success"
- `script_execution_time`: Number (e.g., 0.11)
- `script_name`: "test_script.bat"
- `created_at`: Timestamp

### Step 3: Verify in Database (Optional)

You can also check directly in MySQL:

```sql
USE git_webhooks;
SELECT * FROM webhook_events ORDER BY created_at DESC LIMIT 5;
```

---

## 📋 What Gets Saved to Database

When you send a POST request to `/webhook-test/<branch>` or `/webhook/<branch>`, the following data is automatically saved to the `webhook_events` table:

1. **Basic Webhook Data:**
   - `project_name`
   - `repository_name`
   - `repository_url`
   - `clone_url`
   - `event_type` (e.g., "push")
   - `branch`
   - `commit_message`
   - `commit_id`
   - `author_name`
   - `author_email`
   - `timestamp`
   - `created_at` (auto-generated)

2. **Script Execution Data (if script_path provided):**
   - `script_output` (LONGTEXT) - Full script output as array
   - `script_status` (VARCHAR) - "success", "failed", "error", or "timeout"
   - `script_execution_time` (DECIMAL) - Execution time in seconds
   - `script_name` (VARCHAR) - Script file name

---

## 🔍 Troubleshooting

### If data is not saving:

1. **Check Server Logs:**
   - Look for "✅ SUCCESS: Webhook event saved to database" message
   - Check for any error messages

2. **Verify Database Connection:**
   ```
   GET http://localhost:5000/debug
   ```
   Should show `"database_connected": true`

3. **Check Database Credentials:**
   - Verify in `db_config.py` that credentials are correct
   - Ensure MySQL server is running
   - Test connection: `python create_mysql_db.py`

4. **Check Table Exists:**
   ```sql
   USE git_webhooks;
   SHOW TABLES;
   DESCRIBE webhook_events;
   ```

---

## ✅ Success Indicators

You'll know data is saved when:

1. **API Response:** You get a success response from POST request
2. **GET Request:** `/webhook-events` shows your event
3. **Server Logs:** Shows "✅ SUCCESS: Webhook event saved to database"
4. **Database:** Direct SQL query shows the record

---

## 📝 Example Complete Flow

1. **Send POST:**
   ```
   POST http://localhost:5000/webhook-test/main?script_path=C:\Users\Zeenal Bhalodiya\OneDrive\Desktop\Morphsync\git-webhooks\test_script.bat
   ```

2. **Response:**
   ```json
   {
     "status": "success",
     "message": "TEST webhook received and processing started",
     "project": "My First Project",
     "response_time_ms": "2.45",
     "processing": "background",
     "test_mode": true
   }
   ```

3. **Check Saved Data:**
   ```
   GET http://localhost:5000/webhook-events
   ```

4. **Verify:**
   - Event appears in the list
   - Has all fields populated
   - Script execution data is present (if script was executed)

