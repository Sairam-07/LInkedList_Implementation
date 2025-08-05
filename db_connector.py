import os
import sqlite3

# ✅ Use raw string to avoid \U issues in Windows paths
songs_folder = r"C:\Users\HP\OneDrive\Desktop\LinkedList_Project\songs"
db_path = r"C:\Users\HP\OneDrive\Desktop\LinkedList_Project\database.db"


# ✅ Create or connect to SQLite DB
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# ✅ Create songs table
cursor.execute('''
CREATE TABLE IF NOT EXISTS songs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    file_path TEXT NOT NULL
)
''')

# ✅ Insert songs into the table
for filename in os.listdir(songs_folder):
    if filename.endswith(".mp3"):
        full_path = os.path.join(songs_folder, filename)
        title = os.path.splitext(filename)[0]

        cursor.execute("INSERT INTO songs (title, file_path) VALUES (?, ?)", (title, full_path))

conn.commit()
conn.close()

print("✅ Songs inserted successfully into the database.")


# # Test: View inserted songs
# conn = sqlite3.connect(db_path)
# cursor = conn.cursor()

# cursor.execute("SELECT * FROM songs")
# rows = cursor.fetchall()

# for row in rows:
#     print(row)

# conn.close()
