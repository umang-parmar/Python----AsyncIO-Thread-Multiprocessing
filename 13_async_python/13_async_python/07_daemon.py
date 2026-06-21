import threading
import time

def monitor_tea_temp():
    while True:
        print(f"Monitoring tea temperature...")
        time.sleep(2)

t = threading.Thread(target=monitor_tea_temp, daemon=True)
t.start()

print("Main program done")

# deamon:-backgroud thread which is automatically shutdown when program exit
# Ex..logging,monitoring  The background task keeps printing messages.
# But as soon as the main program finishes, the daemon thread is terminated automatically.