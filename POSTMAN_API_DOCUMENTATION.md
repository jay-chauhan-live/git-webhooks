# Postman API Documentation for Git Webhooks

Base URL: `http://localhost:5000`

---

## 🔵 GET Endpoints

### 1. Health Check
**URL:** `GET http://localhost:5000/`

**Description:** Check if the server is running

**Headers:** None required

**Response:**
```json
{
  "status": "success",
  "message": "Webhook handler is deployed and running successfully."
}
```

---

### 2. Debug Information
**URL:** `GET http://localhost:5000/debug`

**Description:** Get current configuration, projects, and database connection status

**Headers:** None required

**Response:**
```json
{
  "projects_count": 3,
  "projects": ["my_first_project", "another_project", "test_project"],
  "project_details": {
    "my_first_project": {
      "deploy_script": "/path/to/my_first_project/deploy_script.sh",
      "slack_webhook": "https://hooks.slack.com/services/XXX/YYY/ZZZ",
      "name": "My First Project"
    }
  },
  "database_connected": true
}
```

---

### 3. Get Project Secrets
**URL:** `GET http://localhost:5000/get-secrets`

**Description:** Get secret keys for all projects (used for webhook signature validation)

**Headers:** None required

**Response:**
```json
{
  "secrets": {
    "My First Project": "6sFzqHpY4VnJDyMxOqH7W00gOiUgI517",
    "Another Project": "1mRN40esffGBrKEQS98wdTrQ2beiMY5j"
  }
}
```

---

### 4. Get All Webhook Events
**URL:** `GET http://localhost:5000/webhook-events`

**Description:** Get all webhook events from database (saved events with script execution data)

**Headers:** None required

**Response:**
```json
{
  "events": [
    {
      "id": 1,
      "project_name": "test-repo",
      "repository_name": "test-repo",
      "repository_url": "https://github.com/user/test-repo",
      "clone_url": "https://github.com/user/test-repo.git",
      "event_type": "push",
      "branch": "main",
      "commit_message": "Test commit",
      "commit_id": "abc123",
      "author_name": "John Doe",
      "author_email": "john@example.com",
      "timestamp": "2025-12-11T11:24:54Z",
      "script_output": [
        "Test Script Started",
        "Current time: 11-12-2025 11:24:54.08",
        "This is a test script to verify webhook execution!",
        "Script finished successfully!"
      ],
      "script_status": "success",
      "script_execution_time": 0.11,
      "script_name": "test_script.bat",
      "created_at": "2025-12-11T11:24:54.000000"
    }
  ],
  "count": 1
}
```

---

### 5. Get Specific Webhook Event by ID
**URL:** `GET http://localhost:5000/webhook-events/{event_id}`

**Description:** Get a specific webhook event by its ID

**Example:** `GET http://localhost:5000/webhook-events/1`

**Headers:** None required

**Response:**
```json
{
  "success": true,
  "event": {
    "id": 1,
    "project_name": "test-repo",
    "repository_name": "test-repo",
    "repository_url": "https://github.com/user/test-repo",
    "clone_url": "https://github.com/user/test-repo.git",
    "event_type": "push",
    "branch": "main",
    "commit_message": "Test commit",
    "commit_id": "abc123",
    "author_name": "John Doe",
    "author_email": "john@example.com",
    "timestamp": "2025-12-11T11:24:54Z",
    "script_output": ["Line 1", "Line 2"],
    "script_status": "success",
    "script_execution_time": 0.11,
    "script_name": "test_script.bat",
    "created_at": "2025-12-11T11:24:54.000000"
  }
}
```

---

### 6. Get Script Output for Event
**URL:** `GET http://localhost:5000/webhook-events/{event_id}/script-output`

**Description:** Get only script execution details for a specific event

**Example:** `GET http://localhost:5000/webhook-events/1/script-output`

**Headers:** None required

**Response:**
```json
{
  "success": true,
  "event_id": 1,
  "script_name": "test_script.bat",
  "script_status": "success",
  "script_execution_time": 0.11,
  "script_output": [
    "Test Script Started",
    "Current time: 11-12-2025 11:24:54.08",
    "This is a test script to verify webhook execution!",
    "Script finished successfully!"
  ]
}
```

---

## 🔴 POST Endpoints

### 1. Add New Project
**URL:** `POST http://localhost:5000/add-project`

**Description:** Add a new project configuration to the database

**Headers:**
```
Content-Type: application/json
```

**Body (JSON):**
```json
{
  "name": "My New Project",
  "deploy_script": "C:\\path\\to\\deploy_script.bat",
  "slack_webhook": "https://hooks.slack.com/services/YOUR/SLACK/WEBHOOK"
}
```

**Response:**
```json
{
  "message": "Project 'My New Project' added successfully!",
  "project_name": "My New Project",
  "secret_key": "auto-generated-64-character-secret-key",
  "webhook_url": "http://localhost:5000/webhook/main",
  "timestamp": "11 Dec, 2025 04:30 PM"
}
```

**Note:** The secret key is auto-generated and used for webhook signature validation.

---

### 2. Test Webhook (No Signature Validation)
**URL:** `POST http://localhost:5000/test-webhook`

**Description:** Test webhook without signature validation (for testing purposes)

**Headers:**
```
Content-Type: application/json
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
    "message": "Test commit message",
    "id": "abc123def456",
    "author": {
      "name": "John Doe",
      "email": "john@example.com"
    },
    "timestamp": "2025-12-11T11:24:54Z"
  },
  "commits": [
    {
      "message": "Test commit message",
      "id": "abc123def456",
      "author": {
        "name": "John Doe",
        "email": "john@example.com"
      },
      "timestamp": "2025-12-11T11:24:54Z"
    }
  ],
  "script_path": "C:\\path\\to\\test_script.bat"
}
```

**Response:**
```json
{
  "status": "success",
  "message": "Test webhook received (no signature validation)",
  "received_data": {
    "repository": "test-repo",
    "branch": "main",
    "commit_message": "Test commit message"
  }
}
```

**Note:** This endpoint does NOT save to database. Use `/webhook-test/<branch>` for testing with database saving.

---

### 3. Test Webhook with Database Saving
**URL:** `POST http://localhost:5000/webhook-test/{branch}`

**Description:** Test webhook that saves to database (no signature validation required)

**Example:** `POST http://localhost:5000/webhook-test/main`

**Headers:**
```
Content-Type: application/json
X-GitHub-Event: push
```

**Query Parameters (Optional):**
- `script_path`: Path to script to execute (e.g., `?script_path=C:\path\to\script.bat`)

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
    "message": "Test commit message",
    "id": "abc123def456",
    "author": {
      "name": "John Doe",
      "email": "john@example.com"
    },
    "timestamp": "2025-12-11T11:24:54Z"
  },
  "commits": [
    {
      "message": "Test commit message",
      "id": "abc123def456",
      "author": {
        "name": "John Doe",
        "email": "john@example.com"
      },
      "timestamp": "2025-12-11T11:24:54Z"
    }
  ],
  "script_path": "C:\\path\\to\\test_script.bat"
}
```

**Response:**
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

**Note:** 
- This saves to database ✅
- Script execution happens in background
- Check `/webhook-events` endpoint to see saved data

---

### 4. Production Webhook (With Signature Validation)
**URL:** `POST http://localhost:5000/webhook/{branch}`

**Description:** Production webhook endpoint with signature validation (saves to database)

**Example:** `POST http://localhost:5000/webhook/main`

**Headers:**
```
Content-Type: application/json
X-GitHub-Event: push
X-Hub-Signature-256: sha256=<computed_signature>
```

**Query Parameters (Optional):**
- `script_path`: Path to script to execute (e.g., `?script_path=C:\path\to\script.bat`)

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
    "message": "Test commit message",
    "id": "abc123def456",
    "author": {
      "name": "John Doe",
      "email": "john@example.com"
    },
    "timestamp": "2025-12-11T11:24:54Z"
  },
  "commits": [
    {
      "message": "Test commit message",
      "id": "abc123def456",
      "author": {
        "name": "John Doe",
        "email": "john@example.com"
      },
      "timestamp": "2025-12-11T11:24:54Z"
    }
  ],
  "script_path": "C:\\path\\to\\test_script.bat"
}
```

**Response:**
```json
{
  "status": "success",
  "message": "Webhook received and processing started",
  "project": "My First Project",
  "response_time_ms": "2.45",
  "processing": "background"
}
```

**Note:** 
- Requires valid signature in `X-Hub-Signature-256` header
- Get secret from `/get-secrets` endpoint
- Saves to database ✅
- Script execution happens in background

---

## 📝 Complete Example: Testing Full Flow

### Step 1: Check Server Status
```
GET http://localhost:5000/
```

### Step 2: Get Project Secrets
```
GET http://localhost:5000/get-secrets
```
Copy the secret key for your project.

### Step 3: Add a Test Script Path
Create a test script file (e.g., `C:\test_script.bat`):
```batch
@echo off
echo Test Script Started
echo Current time: %date% %time%
echo This is a test script to verify webhook execution!
echo Script finished successfully!
```

### Step 4: Test Webhook with Script Execution
```
POST http://localhost:5000/webhook-test/main?script_path=C:\test_script.bat
```

**Headers:**
```
Content-Type: application/json
X-GitHub-Event: push
```

**Body:**
```json
{
  "repository": {
    "name": "test-repo",
    "html_url": "https://github.com/user/test-repo",
    "clone_url": "https://github.com/user/test-repo.git"
  },
  "ref": "refs/heads/main",
  "head_commit": {
    "message": "Test commit",
    "id": "abc123",
    "author": {
      "name": "Test User",
      "email": "test@example.com"
    },
    "timestamp": "2025-12-11T11:24:54Z"
  },
  "commits": [
    {
      "message": "Test commit",
      "id": "abc123",
      "author": {
        "name": "Test User",
        "email": "test@example.com"
      },
      "timestamp": "2025-12-11T11:24:54Z"
    }
  ]
}
```

### Step 5: Check Saved Data
```
GET http://localhost:5000/webhook-events
```

You should see the event with:
- `script_output`: Array of script output lines
- `script_status`: "success", "failed", "error", or "timeout"
- `script_execution_time`: Execution time in seconds
- `script_name`: Name of the executed script

---

## 🔑 Important Notes

1. **Database Saving:** All webhook events are automatically saved to the `webhook_events` table with script execution data.

2. **Script Path:** You can provide script path in two ways:
   - Query parameter: `?script_path=C:\path\to\script.bat`
   - JSON body: `{"script_path": "C:\\path\\to\\script.bat"}`

3. **Script Execution:** Scripts are executed in the background. The webhook responds immediately, and script execution happens asynchronously.

4. **Script Output Format:** Script output is stored as an array of lines in the database for easy display.

5. **Windows Scripts:** Use `.bat` or `.cmd` files on Windows. The system automatically handles Windows script execution.

6. **Testing:** Use `/webhook-test/<branch>` for testing without signature validation. Use `/webhook/<branch>` for production with signature validation.

---

## 🚨 Error Responses

### 404 Not Found
```json
{
  "success": false,
  "error": "Webhook event not found"
}
```

### 403 Forbidden (Invalid Signature)
```json
{
  "error": "Invalid signature"
}
```

### 500 Server Error
```json
{
  "error": "Database connection failed"
}
```

---

## 📊 Database Schema

The `webhook_events` table stores:
- Basic webhook data (repository, branch, commit info)
- **Script execution data:**
  - `script_output` (LONGTEXT): Full script output
  - `script_status` (VARCHAR): success, failed, error, timeout
  - `script_execution_time` (DECIMAL): Execution time in seconds
  - `script_name` (VARCHAR): Script file name/path

