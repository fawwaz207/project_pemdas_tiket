import json
import os
from datetime import datetime

DATA_FILE = "cinema_data.json"
DEFAULT_THEME = {
    "primary": "#800000",
    "accent": "#FFD700",
    "bg": "#000000",
    "card": "#FFFFFF",
    "sold": "#4D0000",
    "available": "#FFFFFF",
    "selected": "#FFD700"
}

DEFAULT_DATA = {
    "saldo": 0,
    "riwayat_tiket": [],
    "kursi_terisi": {},   # format: { "Film Title|Studio|Jam": ["A1","B2", ...], ... }
    "films": [            # film objects: { "id": int, "judul": str, "deskripsi": str }
        {"id": 1, "judul": "Film A: Interstellar", "deskripsi": "Sci-fi epic"},
        {"id": 2, "judul": "Film B: The Dark Knight", "deskripsi": "Action/Crime"},
        {"id": 3, "judul": "Film C: Avatar 3D", "deskripsi": "Fantasy/Sci-fi"},
        {"id": 4, "judul": "Film D: Titanic", "deskripsi": "Drama/Romance"}
    ],
    "next_film_id": 5,
    "theme": DEFAULT_THEME
}

def ensure_file():
    if not os.path.exists(DATA_FILE):
        save_data(DEFAULT_DATA)

def load_data():
    ensure_file()
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        # fallback to default
        return DEFAULT_DATA.copy()

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

# — convenience API —
def get_saldo():
    d = load_data()
    return d.get("saldo", 0)

def set_saldo(value):
    d = load_data()
    d["saldo"] = value
    save_data(d)

def get_riwayat():
    d = load_data()
    return d.get("riwayat_tiket", [])

def add_riwayat(ticket_obj):
    d = load_data()
    d.setdefault("riwayat_tiket", []).append(ticket_obj)
    save_data(d)

def get_kursi_terisi(key):
    d = load_data()
    return d.get("kursi_terisi", {}).get(key, [])

def add_kursi_terisi(key, seats):
    d = load_data()
    d.setdefault("kursi_terisi", {}).setdefault(key, []).extend(seats)
    # ensure uniqueness
    d["kursi_terisi"][key] = sorted(list(set(d["kursi_terisi"][key])))
    save_data(d)

def get_films():
    d = load_data()
    return d.get("films", [])

def add_film(judul, deskripsi=""):
    d = load_data()
    fid = d.get("next_film_id", 1)
    f = {"id": fid, "judul": judul, "deskripsi": deskripsi}
    d.setdefault("films", []).append(f)
    d["next_film_id"] = fid + 1
    save_data(d)
    return f

def remove_film(film_id):
    d = load_data()
    films = [f for f in d.get("films", []) if f["id"] != film_id]
    d["films"] = films
    save_data(d)

def find_film(film_id):
    for f in get_films():
        if f["id"] == film_id:
            return f
    return None

def update_theme(theme_dict):
    d = load_data()
    d["theme"] = theme_dict
    save_data(d)

def get_theme():
    d = load_data()
    return d.get("theme", DEFAULT_THEME.copy())
