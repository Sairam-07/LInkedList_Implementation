import tkinter as tk
import pygame as py
import sqlite3
import os

# === Initialize pygame mixer ===
py.init()
py.mixer.init()

# === Database path ===
db_path = r"C:\Users\HP\OneDrive\Desktop\LinkedList_Project\database.db"

# === Fetch songs from database ===
def get_all_songs(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT title, file_path FROM songs")
    songs = cursor.fetchall()
    conn.close()
    return songs

# === Doubly Linked List Implementation ===
class SongNode:
    def __init__(self, title, path):
        self.title = title
        self.path = path
        self.prev = None
        self.next = None

class SongLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None

    def append(self, title, path):
        new_node = SongNode(title, path)
        if not self.head:
            self.head = self.tail = self.current = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node

    def move_next(self):
        if self.current and self.current.next:
            self.current = self.current.next
        return self.current

    def move_prev(self):
        if self.current and self.current.prev:
            self.current = self.current.prev
        return self.current

    def get_all_titles(self):
        titles = []
        node = self.head
        while node:
            titles.append(node.title)
            node = node.next
        return titles

# === Create and populate the linked list ===
songs_list = SongLinkedList()
for title, path in get_all_songs(db_path):
    songs_list.append(title, path)

# === Shuffling the Songs ===
def shuffle_songs():
    import random
    # Step 1: Get songs from DB again
    songs = get_all_songs(db_path)

    # Step 2: Shuffle
    random.shuffle(songs)

    # Step 3: Rebuild the linked list
    global songs_list
    songs_list = SongLinkedList()
    for title, path in songs:
        songs_list.append(title, path)

    # Step 4: Update the listbox
    listbox.delete(0, tk.END)  # Clear old items
    for title in songs_list.get_all_titles():
        listbox.insert(tk.END, title)

    # Step 5: Select and play first song
    songs_list.current = songs_list.head
    listbox.select_set(0)
    play_current()


# === Tkinter GUI Setup ===
root = tk.Tk()
root.geometry("500x400")
root.title("DB-Driven Song Player with DLL")

# === Listbox Widget ===
listbox = tk.Listbox(root, width=60, height=10, font=("Arial", 12))
for title in songs_list.get_all_titles():
    listbox.insert(tk.END, title)
listbox.select_set(0)
listbox.pack(pady=16)

# === Sync listbox selection with current node ===
def sync_listbox():
    listbox.selection_clear(0, tk.END)
    index = 0
    node = songs_list.head
    while node and node != songs_list.current:
        index += 1
        node = node.next
    listbox.select_set(index)
    listbox.activate(index)

# === Play current song ===
def play_current():
    node = songs_list.current
    if not node:
        print("No song selected.")
        return
    if os.path.exists(node.path):
        py.mixer.music.load(node.path)
        py.mixer.music.play()
        print(f"Playing: {node.title}")
    else:
        print(f"File not found: {node.path}")

# === Manual listbox selection ===
def on_listbox_select(event):
    selected_index = listbox.curselection()
    if not selected_index:
        return
    index = selected_index[0]
    node = songs_list.head
    for _ in range(index):
        node = node.next
    songs_list.current = node
    play_current()

listbox.bind('<<ListboxSelect>>', on_listbox_select)

# === Play Button ===
def play_selected():
    if songs_list.current:
        play_current()
    else:
        print("No song selected.")

play_btn = tk.Button(root, text="▶️ Play", font=("Arial", 14), command=play_selected)
play_btn.pack(pady=2)

# === Next Song Button ===
def next_song():
    songs_list.move_next()
    sync_listbox()
    play_current()

next_btn = tk.Button(root, text="⏭️ Next", font=("Arial", 14), command=next_song)
next_btn.pack(pady=2)

# === Previous Song Button ===
def prev_song():
    songs_list.move_prev()
    sync_listbox()
    play_current()

prev_btn = tk.Button(root, text="⏮️ Prev", font=("Arial", 14), command=prev_song)
prev_btn.pack(pady=2)


shuffle_btn = tk.Button(root, text="⏭️ shuffle", font=("Arial", 14), command=shuffle_songs)
shuffle_btn.pack(pady=2)

# === Start the GUI loop ===
root.mainloop()
