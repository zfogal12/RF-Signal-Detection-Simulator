import tkinter as tk
from tkinter import ttk

root = tk.Tk()

root.title("RF Signal Detection Simulator")

root.geometry("500x350")

title = ttk.Label(
    root,
    text="RF Signal Detection Simulator",
    font=("Arial",16)
)

title.pack(pady=15)

ttk.Label(root,text="Frequency 1 (Hz)").pack()

freq1 = ttk.Entry(root)
freq1.pack()

ttk.Label(root,text="Frequency 2 (Hz)").pack()

freq2 = ttk.Entry(root)
freq2.pack()

ttk.Label(root,text="Frequency 3 (Hz)").pack()

freq3 = ttk.Entry(root)
freq3.pack()

ttk.Label(root,text="Noise Level").pack()

noise = ttk.Entry(root)
noise.pack()

button = ttk.Button(
    root,
    text="Generate Spectrum"
)

button.pack(pady=20)

root.mainloop()