# Postman Quick Reference - Git Webhooks API

## 🚀 Quick Start URLs

### GET Requests (View Data)

1. **Health Check**
   ```
   GET http://localhost:5000/
   ```

2. **Get All Webhook Events** (Shows saved data with script execution)
   ```
   GET http://localhost:5000/webhook-events
   ```

3. **Get Specific Event by ID**
   ```
   GET http://localhost:5000/webhook-events/1
   ```

4. **Get Script Output for Event**
   ```
   GET http://localhost:5000/webhook-events/1/script-output
   ```

5. **Get Project Secrets** (For signature validation)
   ```
   GET http://localhost:5000/get-secrets
   ```

6. **Debug Info**
   ```
   GET http://localhost:5000/debug
   ```

---

### POST Requests (Save to Database)

#### 1. Test Webhook with Script Execution (RECOMMENDED FOR TESTING)
**URL:** `POST http://localhost:5000/webhook-test/main?script_path=C:\Users\Zeenal Bhalodiya\OneDrive\Desktop\Morphsync\git-webhooks-main\git-webhooks-main\test_script.bat`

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

**✅ This saves to database with script execution data!**

---

#### 2. Add New Project
**URL:** `POST http://localhost:5000/add-project`

**Headers:**
```
Content-Type: application/json
```

**Body (JSON):**
```json
{
  "name": "My Test Project",
  "deploy_script": "C:\\path\\to\\deploy.bat",
  "slack_webhook": "https://hooks.slack.com/services/YOUR/WEBHOOK/URL"
}
```

---

#### 3. Production Webhook (With Signature)
**URL:** `POST http://localhost:5000/webhook/main?script_path=C:\path\to\script.bat`

**Headers:**
```
Content-Type: application/json
X-GitHub-Event: push
X-Hub-Signature-256: sha256=<your_computed_signature>
```

**Body:** Same as test webhook above

**Note:** Requires valid signature. Get secret from `/get-secrets` endpoint.

---

## 📋 Complete Testing Flow

### Step 1: Check Server
```
GET http://localhost:5000/
```

### Step 2: Send Test Webhook with Script
```
POST http://localhost:5000/webhook-test/main?script_path=C:\Users\Zeenal Bhalodiya\OneDrive\Desktop\Morphsync\git-webhooks-main\git-webhooks-main\test_script.bat
```

**Headers:**
- `Content-Type: application/json`
- `X-GitHub-Event: push`

**Body:** Use the JSON from above

### Step 3: Check Saved Data
```
GET http://localhost:5000/webhook-events
```

You should see:
- `script_output`: Array of script lines
- `script_status`: "success"
- `script_execution_time`: Number (e.g., 0.11)
- `script_name`: "test_script.bat"

---

## 📝 Important Notes

1. **All webhook events are automatically saved to database** ✅
2. **Script path can be in query parameter OR JSON body**
3. **Script execution happens in background** (webhook responds immediately)
4. **Use `/webhook-test/<branch>` for testing** (no signature needed)
5. **Use `/webhook/<branch>` for production** (requires signature)

---

## 🔍 Verify Database Saving

After sending a POST request, immediately check:
```
GET http://localhost:5000/webhook-events
```

The latest event should appear at the top with all script execution details!

