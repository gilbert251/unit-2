#need to add images for songs selection using PIL. remember:cannot use mutagen since it doesn not work on windows
from tkinter import filedialog
import PIL
import tkinter as tk
from tkinter import messagebox
import os,sys
import pygame
from PIL import Image, ImageTk
pygame.mixer.init()

window = tk.Tk()
window.title("Music Player")
window.configure(bg="#e8eef7")
window.geometry("1000x800")


def load_songs():
    mp3_files = [file for file in os.listdir('.') if file.lower().endswith('.mp3')]
    song_list.delete(0, tk.END)#tk.END tells where the end of a string is

    if not mp3_files:
        song_list.insert(tk.END, "No .mp3 files found")
        song_list.config(state="disabled")
        play.config(state="disabled")
        return

    for song in mp3_files:
        song_list.insert(tk.END, os.path.splitext(song)[0])

def play_music():
    try:
        selected = song_list.curselection()
        if not selected:
            messagebox.showwarning("Please click on a song in the list first!")
            return

        song_title = song_list.get(selected[0])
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
    #Stops the currently playing music.
    pygame.mixer.music.stop()
    status_label.config(text="Music stopped.")
#need to add images for songs selection using PIL. remember:cannot use mutagen since it doesn not work on windows
def update_cover_art():
    supported_extensions = ['.png', '.jpg', '.jpeg', '.webp']
    image_path=None

    # opens the image
    for ext in supported_extensions:
        if os.path.exists(f"{song_title}{ext}"):
            image_path = f"{song_title}{ext}"
            break

    if image_path:
        img = Image.open(image_path)
        img = img.resize((300, 300), Image.LANCZOS)
        photo = ImageTk.PhotoImage(img)
        
        art_label.config(image=photo, text="")
        art_label.image = photo  # Keep a reference so Python doesn't delete it
    else:
        # Fallback if no matching image is found in the folder
        art_label.config(image="", text="No Cover Art", fg="white", font=("Arial", 12, "bold"))
        art_label.image = None

    img = Image.open(x)
    
    # resize the image and apply a high-quality down sampling filter
    img = img.resize((250, 250), Image.LANCZOS)

    # PhotoImage class is used to add image to widgets, icons etc
    img = ImageTk.PhotoImage(img)
 
    # create a label
    panel = Label(root, image = img)
    
    # set the image as img 
    panel.image = img
    panel.grid(row = 2)

title = tk.Label(
    window, text="Music Player",
    font=("Arial", 18, "bold"), fg="#1a365d", bg="#e8eef7",
)
title.pack(pady=(15, 15))

status_label = tk.Label(window, text="Select a song to play", font=("Arial", 9), fg="#4a5568", bg="#e8eef7")
status_label.pack()

# Song List
song_list = tk.Listbox(window, width=20, height=5, font=("Arial", 10))
song_list.pack(pady=10, padx=10)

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
#replace this big red box with the cover art of the selected song
art_frame = tk.Frame(window, width=300, height=300, bg="#d41c1c")
art_frame.pack(pady=20)
art_frame.pack_propagate(False)

# Load available songs 
load_songs()

window.mainloop()
