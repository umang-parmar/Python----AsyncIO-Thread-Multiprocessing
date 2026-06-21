import threading
import time

def monitor_tea_temp():
    while True:
        print(f"Monitoring tea temperature...") # aa print thaya j krse main program patya pachhi pan
        time.sleep(2)

t = threading.Thread(target=monitor_tea_temp)
t.start()

print("Main program done")
#aa program hamesha chalu j rehse 

# For Profilig: python -m cProfile -s time 08_non_deamon.py
# Profiling means measuring where your program spends its time and resources.
#at first: import cProfile >> at last: cProfile.run("main()")