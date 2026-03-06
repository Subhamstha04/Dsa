import tkinter as tk
from tkinter import ttk
import threading
import time
import random

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Multi-threaded Weather Collector")
        self.cities = ["Kathmandu", "Pokhara", "Lalitpur", "Biratnagar", "Bharatpur"]
        
        # UI Elements
        self.btn_sequential = tk.Button(root, text="Run Sequential", command=self.run_sequential)
        self.btn_sequential.pack(pady=5)
        
        self.btn_parallel = tk.Button(root, text="Run Parallel (Threads)", command=self.run_parallel)
        self.btn_parallel.pack(pady=5)
        
        self.tree = ttk.Treeview(root, columns=("City", "Temp", "Status"), show='headings')
        self.tree.heading("City", text="City")
        self.tree.heading("Temp", text="Temperature")
        self.tree.heading("Status", text="Status")
        self.tree.pack(padx=10, pady=10)
        
        self.label_time = tk.Label(root, text="Time taken: 0.00s", font=('Arial', 10, 'bold'))
        self.label_time.pack(pady=5)

    def fetch_weather(self, city):
        """Simulates fetching weather data from an API."""
        time.sleep(1)  # Simulates 1 second network latency
        temp = f"{random.randint(15, 30)}°C"
        return (city, temp, "Completed")

    def run_sequential(self):
        self.clear_table()
        start_time = time.perf_counter()
        
        for city in self.cities:
            data = self.fetch_weather(city)
            self.tree.insert("", "end", values=data)
            self.root.update() # Update UI during process
            
        end_time = time.perf_counter()
        self.label_time.config(text=f"Sequential Time: {end_time - start_time:.2f}s")

    def run_parallel(self):
        self.clear_table()
        start_time = time.perf_counter()
        threads = []
        results = []

        def thread_task(city):
            data = self.fetch_weather(city)
            results.append(data)

        # Start a thread for each city
        for city in self.cities:
            t = threading.Thread(target=thread_task, args=(city,))
            threads.append(t)
            t.start()

        # Wait for all threads to finish
        for t in threads:
            t.join()

        # Update UI with all results
        for res in results:
            self.tree.insert("", "end", values=res)
            
        end_time = time.perf_counter()
        self.label_time.config(text=f"Parallel (Multi-threaded) Time: {end_time - start_time:.2f}s")

    def clear_table(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()