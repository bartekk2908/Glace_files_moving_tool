import tkinter as tk
from tkinter import filedialog, messagebox
import shutil
import os
import sys


if getattr(sys, 'frozen', False):
    tool_directory = os.path.dirname(sys.executable)
else:
    tool_directory = os.path.dirname(os.path.abspath(__file__))

config_file = os.path.join(tool_directory, "config.txt")
game_directory = ""

def validate_and_setup_game(folder):
    maps_dir = os.path.join(folder, "Maps")
    music_dir = os.path.join(folder, "Music")
    exe_file = os.path.join(folder, "Glace.exe")

    if not (os.path.isdir(maps_dir) and os.path.isdir(music_dir) and os.path.isfile(exe_file)):
        return False

    original_music_target = os.path.join(tool_directory, "_music_source", "originalMusic")
    if not os.path.isdir(original_music_target):
        try:
            os.makedirs(os.path.join(tool_directory, "_music_source"), exist_ok=True)
            shutil.copytree(music_dir, original_music_target, dirs_exist_ok=True)
            print("Created backup of original Music.")
        except Exception as e:
            print(f"Failed to backup Music: {e}")

    original_intro_target = os.path.join(tool_directory, "_Intro1_original.MAP")
    if not os.path.isfile(original_intro_target):
        intro_source = os.path.join(maps_dir, "Intro1.MAP")
        if os.path.isfile(intro_source):
            try:
                shutil.copy2(intro_source, original_intro_target)
                print("Created backup of Intro1.MAP.")
            except Exception as e:
                print(f"Failed to backup Intro1.MAP: {e}")
                
    return True

def save_config(path):
    try:
        with open(config_file, "w") as f:
            f.write(path)
    except Exception as e:
        print(f"Failed to save configuration: {e}")

def load_config():
    if os.path.exists(config_file):
        try:
            with open(config_file, "r") as f:
                path = f.read().strip()
                if os.path.isdir(path):
                    if validate_and_setup_game(path):
                        return path
        except Exception:
            pass
    return ""

def copy_paste_file(file_path, new_file_path):
    if not os.path.isfile(file_path):
        messagebox.showerror("Error", f"Source file does not exist:\n{file_path}")
        return
    try:
        shutil.copy2(file_path, new_file_path)
        print(f"Copied: {file_path}")
    except Exception as e:
        messagebox.showerror("Error", f"Copy error:\n{e}")


def copy_paste_directory(directory_path, target_directory_path):
    if not os.path.isdir(directory_path):
        messagebox.showerror("Error", f"Source folder does not exist:\n{directory_path}")
        return
    try:
        shutil.copytree(directory_path, target_directory_path, dirs_exist_ok=True)
        print(f"Copied folder: {directory_path}")
    except Exception as e:
        messagebox.showerror("Error", f"Copy error:\n{e}")

def select_directory():
    global game_directory
    folder = filedialog.askdirectory(title="Select the main Glace game folder")
    if folder:
        if validate_and_setup_game(folder):
            game_directory = folder
            save_config(folder)
            path_label.config(text=f"Selected folder:\n{game_directory}", fg="green")
        else:
            messagebox.showerror("Error", "Selected folder is not a valid Glace directory!\nIt must contain 'Glace.exe', and 'Maps' / 'Music' folders.")

def set_map(map_name):
    if not game_directory:
        messagebox.showwarning("Missing path", "Please select the game folder first!")
        return
    
    if map_name == "_Intro1_original.MAP":
        source = os.path.join(tool_directory, map_name)
    else:
        source = os.path.join(game_directory, "Maps", map_name)
        
    target = os.path.join(game_directory, "Maps", "Intro1.MAP")
    copy_paste_file(source, target)

def set_music(state):
    if not game_directory:
        messagebox.showwarning("Missing path", "Please select the game folder first!")
        return
    
    music_source_folder = "originalMusic" if state == "ON" else "soundlessMusic"
    source = os.path.join(tool_directory, "_music_source", music_source_folder)
    target = os.path.join(game_directory, "Music")
    copy_paste_directory(source, target)

playable_levels = [
    "Grass1.MAP",
    "Grass2.MAP",
    "Grass3.MAP",
    None,
    "Swamp1.MAP",
    "Swamp2.MAP",
    "Swamp3.MAP",
    "WKBattle.MAP",
    "Frosty1.MAP",
    "Frosty2.MAP",
    "Frosty3.MAP",
    "FrostyFight.MAP",
    "Lab1.MAP",
    "Lab2.MAP",
    "Lab3.MAP",
    "FinalBattle.MAP",
]

cutscenes = [
    "_Intro1_original.MAP",
    "RocketSite1.MAP",
    "Space1.MAP",
    "IntroCrash.MAP",
    "Meanwhile.MAP",
    "YellowBead.MAP",
    "Sad1.MAP",
    "Sad2.MAP",
    "Sad3.MAP",
    "BurningTree.MAP",
    "GoingUp.MAP",
    "GoingDown.MAP",
    "GlaceIsComing.MAP",
    "Ending1.MAP",
    "Ending2.MAP",
    "Ending3.MAP",
    "Ending4.MAP",
    "Ending5.MAP",
    "Credits.MAP",
    "Title1.MAP",
]

reset = "_Intro1_original.MAP"

music_dir = [
    "_music_source\\originalMusic",
    "_music_source\\soundlessMusic",
]

root_directory = ".\\"
maps_target_directory = "Maps\\"
music_target_directory = "Music\\"


root = tk.Tk()
root.title("Glace files moving tool")
root.geometry("375x600")
root.minsize(width=300, height=270)

frame_dir = tk.Frame(root)
frame_dir.pack(fill="x", padx=10, pady=10)

btn_dir = tk.Button(frame_dir, text="📁 Change game folder", font=("Arial", 10), command=select_directory)
btn_dir.pack(fill="x")

path_label = tk.Label(frame_dir, text="Loading...", fg="black", wraplength=340)
path_label.pack(pady=5)

game_directory = load_config()
if game_directory:
    path_label.config(text=f"Selected folder:\n{game_directory}", fg="green")
else:
    path_label.config(text="Selected folder:\nNot set (Select a folder!)", fg="red")

frame1 = tk.LabelFrame(root, text="Playable maps", padx=7, pady=7)
frame1.pack(fill="both", expand=True, padx=8, pady=4)

COLUMN_NUMBER_1 = 4
for i in range(len(playable_levels)):
    if i == 3:
        continue
    row = i // COLUMN_NUMBER_1
    column = i % COLUMN_NUMBER_1
    button = tk.Button(
        frame1,
        text=f"{playable_levels[i].split('.')[0]}",
        font=("Arial", 10, "bold"),
        command=lambda num=i: set_map(playable_levels[num])
    )
    button.grid(row=row, column=column, padx=2, pady=2, sticky="nsew")

for j in range(COLUMN_NUMBER_1):
    frame1.grid_columnconfigure(j, weight=1, uniform="1")
for j in range(4):
    frame1.grid_rowconfigure(j, weight=1, uniform="1")

frame2 = tk.LabelFrame(root, text="Cutscenes maps", padx=7, pady=7)
frame2.pack(fill="both", expand=True, padx=8, pady=4)

COLUMN_NUMBER_2 = 5
for i in range(len(cutscenes)):
    row = i // COLUMN_NUMBER_2
    column = i % COLUMN_NUMBER_2
    button = tk.Button(
        frame2,
        text=f"{cutscenes[i].split('.')[0]}",
        font=("Arial", 8),
        command=lambda num=i: set_map(cutscenes[num])
    )
    button.grid(row=row, column=column, padx=2, pady=2, sticky="nsew")

for j in range(COLUMN_NUMBER_2):
    frame2.grid_columnconfigure(j, weight=1, uniform="2")
for j in range(4):
    frame2.grid_rowconfigure(j, weight=1, uniform="2")

frame3 = tk.Frame(root)
frame3.pack(fill="x", padx=10, pady=10)

button = tk.Button(
    frame3,
    text="RESET",
    font=("Arial", 12, "bold"),
    command=lambda: set_map(reset)
)
button.pack(fill='x', ipady=8)

frame4 = tk.LabelFrame(root, text="Game music", padx=7, pady=7)
frame4.pack(fill="both", expand=True, padx=10, pady=5)

button = tk.Button(
    frame4,
    text="ON",
    font=("Arial", 14, "bold"),
    bg="#4CAF50",
    fg="white",
    command=lambda: set_music("ON")
)
button.grid(row=0, column=0, sticky='nsew', padx=1, pady=1)

button = tk.Button(
    frame4,
    text="OFF",
    font=("Arial", 14, "bold"),
    bg="#f44336",
    fg="white",
    command=lambda: set_music("OFF")
)
button.grid(row=0, column=1, sticky='nsew', padx=1, pady=1)

frame4.grid_columnconfigure(0, weight=1)
frame4.grid_columnconfigure(1, weight=1)
frame4.grid_rowconfigure(0, weight=1)

root.mainloop()