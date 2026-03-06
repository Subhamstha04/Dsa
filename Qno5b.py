import tkinter as tk
import threading
import queue
import time
import requests  # Assume available or simulate

cities = ["Kathmandu", "Pokhara", "Biratnagar", "Nepalgunj", "Dhangadhi"]
API_KEY = "your_openweathermap_key"  # Replace

def fetch_weather(city, q):
    time.sleep(2)  # Simulate
    # url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"
    # resp = requests.get(url).json()
    data = {"temp": 20, "humidity": 60, "pressure": 1013}  # Fake
    q.put((city, data))

def sequential_fetch():
    start = time.time()
    for city in cities:
        fetch_weather(city, queue.Queue())  # Dummy
    return time.time() - start

root = tk.Tk()
root.title("Weather Collector")

data_label = tk.Label(root, text="")
data_label.pack()

q = queue.Queue()

def fetch_parallel():
    start = time.time()
    threads = [threading.Thread(target=fetch_weather, args=(city, q)) for city in cities]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    par_time = time.time() - start
    
    seq_time = sequential_fetch()
    
    data = {}
    while not q.empty():
        city, d = q.get()
        data[city] = d
    
    text = "\n".join(f"{city}: Temp {d['temp']}, Hum {d['humidity']}, Press {d['pressure']}" for city, d in data.items())
    text += f"\nSeq Time: {seq_time}s, Par Time: {par_time}s"
    data_label.config(text=text)
    
    # Bar chart (simple canvas)
    canvas = tk.Canvas(root, width=200, height=100)
    canvas.pack()
    canvas.create_rectangle(10, 100 - seq_time*10, 50, 100, fill="blue")  # Seq
    canvas.create_rectangle(60, 100 - par_time*10, 100, 100, fill="green")  # Par

tk.Button(root, text="Fetch Weather", command=fetch_parallel).pack()

root.mainloop()