# build a clock app with python
import tkinter as tk
from datetime import datetime
import time

def create_clock_window():
    """Create and configure the main clock window"""
    root = tk.Tk()
    root.title("Digital Clock")
    root.geometry("400x150")
    root.configure(bg='black')
    root.resizable(False, False)
    return root

create_clock_window()