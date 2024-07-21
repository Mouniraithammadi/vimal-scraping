import schedule
import time
import subprocess

def run_browser_script():
    subprocess.run(["python3", "browser.py"])

# Schedule the script to run daily at a specific time, e.g., at 8:00 AM
schedule.every().day.at("08:00").do(run_browser_script)

while True:
    schedule.run_pending()
    time.sleep(1)
