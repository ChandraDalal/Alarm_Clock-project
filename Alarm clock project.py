import tkinter as tk
from tkinter import messagebox
import time
import threading

# Alarm function
def alarm():
    alarm_time = f"{hour.get()}:{minute.get()}:{second.get()}"

    while True:
        current_time = time.strftime("%H:%M:%S")

        if current_time == alarm_time:
            messagebox.showinfo("Alarm", "Wake Up! Alarm Time Reached!")
            break

        time.sleep(1)

# Start alarm
def start_alarm():
    t = threading.Thread(target=alarm)
    t.start()

# Main window
root = tk.Tk()
root.title("Alarm Clock")
root.geometry("400x300")

# Title
tk.Label(root, text="Python Alarm Clock", font=("Arial", 20)).pack(pady=10)

# Hour
tk.Label(root, text="Hour").pack()
hour = tk.StringVar()
tk.Entry(root, textvariable=hour).pack()

# Minute
tk.Label(root, text="Minute").pack()
minute = tk.StringVar()
tk.Entry(root, textvariable=minute).pack()

# Second
tk.Label(root, text="Second").pack()
second = tk.StringVar()
tk.Entry(root, textvariable=second).pack()

# Button
tk.Button(root, text="Set Alarm", command=start_alarm, font=("Arial", 14)).pack(pady=20)

root.mainloop()