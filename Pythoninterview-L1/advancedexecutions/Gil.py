import threading 
import time 

#Yes, this code runs under the GIL, but since it performs I/O-bound work (sleep), 
# the GIL is released, allowing true concurrency.


def fetch_data(name):
    print(f"Thread {name}: starting data fetch")
    time.sleep(2) #I/O-wait / blocking system call
    print(f"Thread {name}: data fetch complete")
    

threads=[]
start=time.time()

for i in range(3):
    # 3 threads are created to simulate concurrent data fetching
    thread = threading.Thread(target=fetch_data, args=(i,))
    threads.append(thread)
    print(f"Main    : before starting thread {i}.")
    thread.start() #➡️ Tells OS scheduler: “Run this when you can”

for thread in threads:
    # with join all 3 threads execute one after another
    thread.join() # Do NOT proceed until this thread finishes”


end=time.time()
print(f"Total time taken: {end - start} seconds")