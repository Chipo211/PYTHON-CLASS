#this program is measuring how long tasks take to run
 
import time

def task(name):
    print(f"Starting task {name}")
    time.sleep(2) #blocks the program, it simulates work usig delays, then calculates the total time.-- wait 2 sec b4 continuing
    print(f"Finished task {name}")

start_time = time.time()  #stores the current time (in sec)

task("A")
task("B")
task("C")

end_time = time.time() #captures time after all tasks finish

print("Total time:", end_time - start_time)
