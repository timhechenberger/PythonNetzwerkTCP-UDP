import threading
import time

threadRunning = True
def ThreadFunction(data1, data2):
    global threadRunning
    while threadRunning:
        print (f"{data1} - {data2}")
        data2 += 1
        time.sleep(1)

    print (f"Thread finish: {data1}")

# Start 2 Threads. Same thread function. Different data
th = threading.Thread(target=ThreadFunction, args=("Thread1", 17))
th.start()

th = threading.Thread(target=ThreadFunction, args=("Thread2", 100))
th.start()

# Main Loop
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    threadRunning = False
    print ("finish")