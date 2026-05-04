import tkinter as tk
from tkinter import ttk, messagebox
import json

movies = []

def add_movie():
    title = entry_title.get()
    genre = entry_genre.get()
    year = entry_year.get()
    rating = entry_rating.get()

    if not year.isdigit():
        messagebox.showerror("Ошибка", "Год должен быть числом")
        return

    try:
        rating_val = float(rating)
        if rating_val < 0 or rating_val > 10:
            raise ValueError
    except:
        messagebox.showerror("Ошибка", "Рейтинг должен быть от 0 до 10")
        return

    movie = {
        "title": title,
        "genre": genre,
        "year": int(year),
        "rating": rating_val
    }

    movies.append(movie)
    update_table()
    save_movies()

def update_table(data=None):
    for row in tree.get_children():
        tree.delete(row)

    display_data = data if data else movies

    for m in display_data:
        tree.insert("", "end", values=(m["title"], m["genre"], m["year"], m["rating"]))

def filter_movies():
    genre = entry_filter_genre.get().lower()
    year = entry_filter_year.get()

    filtered = movies

    if genre:
        filtered = [m for m in filtered if genre in m["genre"].lower()]

    if year.isdigit():
        filtered = [m for m in filtered if m["year"] == int(year)]

    update_table(filtered)

def save_movies():
    with open("movies.json", "w") as f:
        json.dump(movies, f, indent=4)

def load_movies():
    global movies
    try:
        with open("movies.json", "r") as f:
            movies = json.load(f)
            update_table()
    except:
        movies = []

root = tk.Tk()
root.title("Movie Library")

tk.Label(root, text="Название").pack()
entry_title = tk.Entry(root)
entry_title.pack()

tk.Label(root, text="Жанр").pack()
entry_genre = tk.Entry(root)
entry_genre.pack()

tk.Label(root, text="Год").pack()
entry_year = tk.Entry(root)
entry_year.pack()

tk.Label(root, text="Рейтинг").pack()
entry_rating = tk.Entry(root)
entry_rating.pack()

tk.Button(root, text="Добавить фильм", command=add_movie).pack()

tree = ttk.Treeview(root, columns=("title","genre","year","rating"), show="headings")
for col in ("title","genre","year","rating"):
    tree.heading(col, text=col)
tree.pack()

tk.Label(root, text="Фильтр по жанру").pack()
entry_filter_genre = tk.Entry(root)
entry_filter_genre.pack()

tk.Label(root, text="Фильтр по году").pack()
entry_filter_year = tk.Entry(root)
entry_filter_year.pack()

tk.Button(root, text="Фильтровать", command=filter_movies).pack()

load_movies()

root.mainloop()
