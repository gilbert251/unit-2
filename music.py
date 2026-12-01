import tkinter as tk
from tkinter import messagebox
import os
import pygame

# Initialize pygame mixer
pygame.mixer.init()

window = tk.Tk()
window.title("Music Player")
window.configure(bg="#e8eef7")
window.geometry("300x330")

def load_songs():
    """Scans the folder for .mp3 files and adds them to the Listbox."""
    mp3_files = [f for f in os.listdir('.') if f.lower().endswith('.mp3')]
    song_list.delete(0, tk.END)
    
    if not mp3_files:
        song_list.insert(tk.END, "No .mp3 files found")
        song_list.config(state="disabled")
        play.config(state="disabled")
        return

    for song in mp3_files:
        song_list.insert(tk.END, os.path.splitext(song)[0])

def play_music():
    """Handles playing the selected song from the list."""
    try:
        selected_indices = song_list.curselection()
        if not selected_indices:
            messagebox.showwarning("Selection Required", "Please click on a song in the list first!")
            return
            
        song_title = song_list.get(selected_indices[0])
        filename = f"{song_title}.mp3"

        if os.path.exists(filename):
            # Stop any currently playing music before loading a new one
            if pygame.mixer.music.get_busy():
                pygame.mixer.music.stop()
                
            pygame.mixer.music.load(filename)
            pygame.mixer.music.play()
            status_label.config(text=f"Now playing: {song_title}")
        else:
            messagebox.showerror("Error", f"Could not find '{filename}' in this folder.")
            
    except pygame.error as e:
        messagebox.showerror("Playback Error", f"Could not decode file.\nDetails: {e}")

def stop_music():
    """Stops the currently playing music."""
    pygame.mixer.music.stop()
    status_label.config(text="Music stopped.")

# --- GUI Elements ---

title = tk.Label(
    window, text="Music Player",
    font=("Arial", 18, "bold"), fg="#1a365d", bg="#e8eef7",
)
title.pack(pady=(15, 5))

status_label = tk.Label(window, text="Select a song to play", font=("Arial", 9), fg="#4a5568", bg="#e8eef7")
status_label.pack()

# Song Listbox (increased height slightly since the entry box was removed)
song_list = tk.Listbox(window, width=28, height=8, font=("Arial", 10))
song_list.pack(pady=10, padx=20)

# Control Buttons Frame
btn_frame = tk.Frame(window, bg="#e8eef7")
btn_frame.pack(pady=5)

play = tk.Button(
    btn_frame, text="Play",
    font=("Arial", 11, "bold"),
    bg="#2b6cb0", fg="white",
    activebackground="#1a4a80", activeforeground="white",
    cursor="hand2", padx=15, pady=4, command=play_music
)
play.pack(side=tk.LEFT, padx=5)

stop = tk.Button(
    btn_frame, text="Stop",
    font=("Arial", 11, "bold"),
    bg="#c53030", fg="white",
    activebackground="#9b2c2c", activeforeground="white",
    cursor="hand2", padx=15, pady=4, command=stop_music
)
stop.pack(side=tk.LEFT, padx=5)

# Load available songs on startup
load_songs()

window.mainloop()
