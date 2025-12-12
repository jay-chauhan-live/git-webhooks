"""
Webhook Script Execution Module
Handles script execution for webhook events
"""
import subprocess
import time
import os
from datetime import datetime


def execute_script(script_path, cwd=None, timeout=300):
    """
    Execute a script and capture its output
    
    Args:
        script_path: Path to the script to execute
        cwd: Working directory for script execution
        timeout: Maximum execution time in seconds (default 5 minutes)
    
    Returns:
        tuple: (output, error, status, execution_time)
            - output: stdout from script
            - error: stderr from script
            - status: 'success', 'failed', 'error', or 'timeout'
            - execution_time: execution time in seconds
    """
    start_time = time.time()
    output = ""
    error = ""
    status = "error"
    
    try:
        # Normalize path (handle backslashes and spaces)
        script_path = os.path.normpath(script_path)
        script_path = os.path.abspath(script_path)  # Get absolute path
        
        # Check if script exists
        if not os.path.exists(script_path):
            return "", f"Script not found: {script_path}", "error", 0.0
        
        # Make script executable (Unix/Linux)
        if os.name != 'nt':  # Not Windows
            os.chmod(script_path, 0o755)
        
        # Execute script
        # On Windows, use cmd.exe to run .bat files properly
        if os.name == 'nt' and (script_path.lower().endswith('.bat') or script_path.lower().endswith('.cmd')):
            # Windows: Use cmd.exe to execute .bat/.cmd files
            # Get script directory for working directory
            script_dir = os.path.dirname(script_path)
            if not script_dir:
                script_dir = cwd or os.getcwd()
            
            # Use subprocess.run() which supports timeout parameter
            result = subprocess.run(
                ['cmd.exe', '/c', script_path],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                cwd=script_dir,
                timeout=timeout,
                shell=False
            )
        else:
            # Unix/Linux or other executables
            result = subprocess.run(
                script_path,
                shell=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                cwd=cwd,
                timeout=timeout
            )
        
        execution_time = time.time() - start_time
        
        output = result.stdout if result.stdout else ""
        error = result.stderr if result.stderr else ""
        
        # Clean up output: strip trailing whitespace but preserve structure
        if output:
            output = output.rstrip()  # Remove trailing newlines/whitespace
        if error:
            error = error.rstrip()
        
        # Determine status based on return code
        if result.returncode == 0:
            status = "success"
        else:
            status = "failed"
            # Include error in output if script failed
            if error:
                output = f"{output}\n--- ERROR ---\n{error}" if output else f"--- ERROR ---\n{error}"
            elif not output:
                output = f"Script exited with return code {result.returncode}"
        
        return output, error, status, round(execution_time, 2)
        
    except subprocess.TimeoutExpired:
        execution_time = time.time() - start_time
        return "", f"Script execution timed out after {timeout} seconds", "timeout", round(execution_time, 2)
    
    except Exception as e:
        execution_time = time.time() - start_time
        error_msg = f"Exception during script execution: {str(e)}"
        import traceback
        error_msg += f"\nTraceback: {traceback.format_exc()}"
        return "", error_msg, "error", round(execution_time, 2)

