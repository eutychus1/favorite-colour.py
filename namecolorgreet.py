import tkinter as tk
from tkinter import messagebox
import pygame

# Initialize pygame mixer for sound
pygame.mixer.init()
try:
    pygame.mixer.music.load("greeting.mp3")  # Add your sound file here
except pygame.error:
    print("Sound file not found. Please add 'greeting.mp3' to the same folder.")

# Function to greet user
def greet():
    name = name_entry.get()
    color = color_entry.get()
    if not name or not color:
        messagebox.showwarning("Missing Info", "Please enter both name and favorite color.")
        return

    greeting = f"Hello, {name}! Your favorite color, {color}, is awesome! 🎨😄"
    result_label.config(text=greeting)
    
    try:
        pygame.mixer.music.play()
    except:
        pass

# App setup
root = tk.Tk()
root.title("Color Greeting App")
root.geometry("500x300")
root.config(bg="#1e1e1e")

# Title
title = tk.Label(root, text="🎉 Welcome to the Color Greeting App 🎉", font=("Arial", 14, "bold"), bg="#1e1e1e", fg="#00ffff")
title.pack(pady=15)

# Name input
tk.Label(root, text="What's your name?", font=("Arial", 12), bg="#1e1e1e", fg="white").pack()
name_entry = tk.Entry(root, font=("Arial", 12), width=30)
name_entry.pack(pady=5)
import tkinter as tk
from tkinter import messagebox
from gtts import gTTS
import pygame
import os
import sys

# Set up base path for PyInstaller
base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))

# Load fallback sound (if voice generation fails)
pygame.mixer.init()
fallback_sound_path = os.path.join(base_path, "greeting.mp3")
try:
    pygame.mixer.music.load(fallback_sound_path)
except:
    print("No fallback greeting.mp3 found.")

# Speak greeting using gTTS
def speak_greeting(text):
    try:
        tts = gTTS(text)
        temp_path = os.path.join(base_path, "voice_greeting.mp3")
        tts.save(temp_path)
        pygame.mixer.music.load(temp_path)
        pygame.mixer.music.play()
    except Exception as e:
        print("gTTS failed:", e)
        pygame.mixer.music.load(fallback_sound_path)
        pygame.mixer.music.play()

# Greet function
def greet():
    name = name_entry.get().strip()
    color = color_entry.get().strip().lower()

    if not name or not color:
        messagebox.showwarning("Missing Info", "Please enter both name and favorite color.")
        return

    greeting = f"Hello, {name}! Your favorite color, {color}, is awesome! 🎨😄"
    result_label.config(text=greeting)

    # Change background
    try:
        root.config(bg=color)
        for widget in root.winfo_children():
            widget.config(bg=color)
    except:
        messagebox.showwarning("Invalid Color", f"'{color}' is not a valid background color. Try 'blue', 'red', etc.")
        return

    # Speak the greeting
    speak_greeting(greeting)

# --- GUI Setup ---
root = tk.Tk()
root.title("Color Greeting App")
root.geometry("550x350")
root.config(bg="black")

title = tk.Label(root, text="🎉 Color Greeting App 🎉", font=("Arial", 14, "bold"), fg="cyan", bg="black")
title.pack(pady=15)

name_label = tk.Label(root, text="What’s your name?", font=("Arial", 12), fg="white", bg="black")
name_label.pack()
name_entry = tk.Entry(root, font=("Arial", 12), width=30)
name_entry.pack(pady=5)

color_label = tk.Label(root, text="What’s your favorite color?", font=("Arial", 12), fg="white", bg="black")
color_label.pack()
color_entry = tk.Entry(root, font=("Arial", 12), width=30)
color_entry.pack(pady=5)

greet_button = tk.Button(root, text="Greet Me!", font=("Arial", 12, "bold"), bg="#00cc99", fg="white", command=greet)
greet_button.pack(pady=15)

result_label = tk.Label(root, text="", font=("Arial", 13), fg="yellow", bg="black", wraplength=500)
result_label.pack(pady=20)

root.mainloop()

# Color input
tk.Label(root, text="What's your favorite color?", font=("Arial", 12), bg="#1e1e1e", fg="white").pack()
color_entry = tk.Entry(root, font=("Arial", 12), width=30)
color_entry.pack(pady=5)

# Greet button
greet_button = tk.Button(root, text="Greet Me!", font=("Arial", 12, "bold"), bg="#00cc99", fg="white", command=greet)
greet_button.pack(pady=15)

# Result label
result_label = tk.Label(root, text="", font=("Arial", 13), bg="#1e1e1e", fg="#ffcc00", wraplength=400)
result_label.pack(pady=10)

# Run app
root.mainloop()
