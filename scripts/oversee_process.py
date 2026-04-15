import os
import subprocess
import sys
from datetime import datetime
from logging_config import setup_logging  # Import centralized logging configuration
import logging
from rename_latest_log import rename_log_file

# Constants
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PARENT_DIR = os.path.dirname(SCRIPT_DIR)
SCRIPTS_DIR = os.path.join(PARENT_DIR, "scripts")
BIN_DIR = os.path.join(PARENT_DIR, "bin")
DOWNLOAD_FOLDER = os.path.join(PARENT_DIR, "attachments")
ARCHIVE_FOLDER = os.path.join(DOWNLOAD_FOLDER, "Archive")
ZIP_FILE_NAME = os.path.join(DOWNLOAD_FOLDER, "Archive.zip")

def get_script_path(script_name):
    return os.path.join(SCRIPTS_DIR, script_name)

def get_executable_path(executable_name):
    return os.path.join(BIN_DIR, executable_name)

# Rename the latest log file
rename_log_file()

# Set up centralized logging
setup_logging()
logger = logging.getLogger(__name__)

# Get the date from the command line argument or default to today's date
if len(sys.argv) == 2:
    try:
        provided_date = sys.argv[1]
        datetime.strptime(provided_date, "%Y.%m.%d")  # Validate date format
        logger.info(f"Using provided date: {provided_date}")
    except ValueError:
        logger.error("❌ Error: The provided date must be in the format YYYY.MM.DD")
        sys.exit(1)
else:
    provided_date = datetime.now().strftime("%Y.%m.%d")
    logger.info(f"No date provided. Defaulting to today's date: {provided_date}")

# Function to execute a script and log its output
def execute_script(script, *args):
    if not os.path.isabs(script):
        script_path = os.path.join(SCRIPT_DIR, script)
    else:
        script_path = script
    script_path = get_script_path(script)
    command = ["python3", script_path] + list(args)
    logger.info(f"Executing: {' '.join(command)}")
    process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    
    for line in iter(process.stdout.readline, ''):
        logger.info(line.strip())
    for line in iter(process.stderr.readline, ''):
        logger.error(line.strip())
    
    process.wait()
    if process.returncode == 0:
        logger.info(f"✅ {script} completed successfully.")
    else:
        logger.error(f"❌ {script} failed with return code {process.returncode}.")
        sys.exit(process.returncode)

def print_and_log_message(msg):
    logger.info(msg)

###################################################################
def step_1():
    logger.info("Cleaning attachments directory...")
    clean_command = "rm -R attachments/*"
    clean_process = subprocess.run(clean_command, shell=True, capture_output=True, text=True)
    if clean_process.returncode == 0:
        logger.info("✅ Attachments directory cleaned successfully.")
    else:
        logger.error(f"❌ Error cleaning attachments directory: {clean_process.stderr}")

    # Print completion message
    print_and_log_message("Step 1/6 completed successfully.")

###################################################################
def step_2():
    execute_script("parse_inbox.py", provided_date)

    # Print completion message
    print_and_log_message("Step 2/6 completed successfully.")

###################################################################
def step_3():
    logger.info("Compiling C++ Executable: Facilities-Maintenance-Engine")

    CMAKE = "/opt/cmake/bin/cmake"

    # Configure
    configure = subprocess.run(
        [CMAKE, "-S", PARENT_DIR, "-B", os.path.join(PARENT_DIR, "build")],
        cwd=PARENT_DIR,
        capture_output=True,
        text=True
    )
    if configure.returncode != 0:
        logger.error(f"❌ CMake configure failed with return code {configure.returncode}.")
        logger.error(configure.stderr)
        sys.exit(1)

    # Build
    build = subprocess.run(
        [CMAKE, "--build", os.path.join(PARENT_DIR, "build")],
        cwd=PARENT_DIR,
        capture_output=True,
        text=True
    )
    if build.returncode == 0:
        logger.info("✅ Compilation completed successfully.")
    else:
        logger.error(f"❌ Compilation failed with return code {build.returncode}.")
        logger.error(build.stderr)
        sys.exit(1)

    print_and_log_message("Step 3/6 completed successfully.")

###################################################################
def step_4():
    logger.info("Executing C++ Executable: Facilities-Maintenance-Engine")
    logger.info("Routine Type: INIT")
    executable_path = get_executable_path("Facilities-Maintenance-Engine")
    process = subprocess.Popen([executable_path, provided_date, "-init"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    
    for line in iter(process.stdout.readline, ''):
        print(line, end='')
        logger.info(line.strip())
    for line in iter(process.stderr.readline, ''):
        print(line, end='')
        logger.error(line.strip())
    
    process.wait()
    if process.returncode == 0:
        logger.info("✅ Facilities-Maintenance-Engine initialization completed successfully.")
    else:
        logger.error(f"❌ Facilities-Maintenance-Engine failed with return code {process.returncode}.")

    # Print completion message
    print_and_log_message("Step 4/6 completed successfully.")

###################################################################
def step_5():
    logger.info("Executing C++ Executable: Facilities-Maintenance-Engine")
    logger.info("Routine Type: RUN")
    executable_path = get_executable_path("Facilities-Maintenance-Engine")
    process = subprocess.Popen([executable_path, provided_date, "-run"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    
    for line in iter(process.stdout.readline, ''):
        print(line, end='')
        logger.info(line.strip())
    for line in iter(process.stderr.readline, ''):
        print(line, end='')
        logger.error(line.strip())
    
    process.wait()
    if process.returncode == 0:
        logger.info("✅ Facilities-Maintenance-Engine initialization completed successfully.")
    else:
        logger.error(f"❌ Facilities-Maintenance-Engine failed with return code {process.returncode}.")

    # Print completion message
    print_and_log_message("Step 5/6 completed successfully.")

###################################################################
def step_6():
    execute_script("append_sheet_injection.py", provided_date)

    # Print completion message
    print_and_log_message("Step 6/6 completed successfully.")


# Main workflow
if __name__ == "__main__":
    try:
        
        # Step 1: Clean attachments directory
        step_1()
        # Step 2: Parse Gmail inbox
        step_2()
        # Step 3: Compile C++ program (Facilities-Maintenance-Engine)
        step_3()
        # Step 4: Run C++ program (Facilities-Maintenance-Engine) in initialization mode
        step_4()
        # Step 5: Run C++ program (Facilities-Maintenance-Engine) in run mode
        step_5()
        # Step 6: Append data to Google Sheets
        step_6()
        
        # Final completion message
        print_and_log_message("✅ Facilities Maintenance Report generation process finished.")

    except Exception as e:
        logger.error(f"❌ An error occurred: {e}")
