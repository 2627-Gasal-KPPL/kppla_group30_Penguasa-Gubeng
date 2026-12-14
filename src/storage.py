import json
import os

DEFAULT_DATA = {
    "monthly_budget": 0,
    "expenses": []
}
def load_data(filepath="expenses.json"):
    if not os.path.exists(filepath):
        save_data(DEFAULT_DATA, filepath)
        return DEFAULT_DATA.copy(), None

    try:
        with open(filepath, "r", encoding="utf-8") as file:
            data = json.load(file)
            if "monthly_budget" not in data or "expenses" not in data:
                return DEFAULT_DATA.copy(), "[WARNING] Format expenses.json tidak valid. Memulai dengan data kosong."
            return data, None
    except (json.JSONDecodeError, IOError):
        return DEFAULT_DATA.copy(), "[WARNING] File expenses.json rusak. Memulai dengan data kosong."


def save_data(data, filepath="expenses.json"):
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)