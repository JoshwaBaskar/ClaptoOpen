import sounddevice as sd
import numpy as np
import time
import os

THRESHOLD = 0.2
clap_times = []

def callback(indata, frames, time_info, status):
    global clap_times

    volume = np.linalg.norm(indata)

    if volume > THRESHOLD:
        now = time.time()
        if clap_times and (now-clap_times[-1]<0.25):
            return
        clap_times.append(now)

        clap_times = [t for t in clap_times if now - t < 1]

        if len(clap_times) >= 2:
            print("Double Clap Detected!")
            os.system("notepad")
            clap_times.clear()

print("Waiting for double clap...")

with sd.InputStream(callback=callback):
    while True:
        time.sleep(100)