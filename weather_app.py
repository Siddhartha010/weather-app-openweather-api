import tkinter as tk
from tkinter import ttk, messagebox
import requests
from datetime import datetime

API_KEY = "619429aeae397afc1263a19544e62f13"
BASE_URL = "https://api.openweathermap.org/data/2.5"


def fetch_weather(city: str):
    current = requests.get(
        f"{BASE_URL}/weather",
        params={"q": city, "appid": API_KEY, "units": "metric"},
        timeout=10,
    )
    current.raise_for_status()

    forecast = requests.get(
        f"{BASE_URL}/forecast",
        params={"q": city, "appid": API_KEY, "units": "metric", "cnt": 40},
        timeout=10,
    )
    forecast.raise_for_status()
    return current.json(), forecast.json()


def parse_daily_forecast(forecast_json: dict) -> list[dict]:
    seen, days = set(), []
    for item in forecast_json["list"]:
        date = datetime.fromtimestamp(item["dt"]).strftime("%A, %b %d")
        if date not in seen:
            seen.add(date)
            days.append({
                "date": date,
                "temp_min": item["main"]["temp_min"],
                "temp_max": item["main"]["temp_max"],
                "description": item["weather"][0]["description"].title(),
                "humidity": item["main"]["humidity"],
            })
        if len(days) == 5:
            break
    return days


def search():
    city = city_var.get().strip()
    if not city:
        messagebox.showwarning("Input Error", "Please enter a city name.")
        return

    try:
        current, forecast = fetch_weather(city)
    except requests.exceptions.HTTPError as e:
        messagebox.showerror("API Error", f"City not found or API error:\n{e}")
        return
    except requests.exceptions.RequestException as e:
        messagebox.showerror("Network Error", f"Could not connect:\n{e}")
        return

    # Update current weather panel
    city_label.config(
        text=f"{current['name']}, {current['sys']['country']}"
    )
    temp_label.config(text=f"{current['main']['temp']:.1f} °C")
    desc_label.config(text=current["weather"][0]["description"].title())
    humidity_label.config(text=f"Humidity: {current['main']['humidity']}%")
    feels_label.config(
        text=f"Feels like: {current['main']['feels_like']:.1f} °C  |  "
             f"Wind: {current['wind']['speed']} m/s"
    )

    # Update forecast table
    for row in forecast_tree.get_children():
        forecast_tree.delete(row)

    for day in parse_daily_forecast(forecast):
        forecast_tree.insert("", "end", values=(
            day["date"],
            f"{day['temp_min']:.1f}",
            f"{day['temp_max']:.1f}",
            f"{day['humidity']}%",
            day["description"],
        ))


# ── GUI Setup ──────────────────────────────────────────────────────────────────
root = tk.Tk()
root.title("Weather App")
root.resizable(False, False)
root.configure(bg="#1e2a3a")

FONT_TITLE = ("Segoe UI", 22, "bold")
FONT_SUB   = ("Segoe UI", 12)
FONT_SMALL = ("Segoe UI", 10)
FG         = "#e8f4fd"
BG         = "#1e2a3a"
ACCENT     = "#4a9eda"
CARD_BG    = "#253447"

# ── Search bar ────────────────────────────────────────────────────────────────
search_frame = tk.Frame(root, bg=BG, pady=12)
search_frame.pack(fill="x", padx=20)

city_var = tk.StringVar()
entry = tk.Entry(search_frame, textvariable=city_var, font=FONT_SUB,
                 width=28, bg=CARD_BG, fg=FG, insertbackground=FG,
                 relief="flat", bd=6)
entry.pack(side="left", ipady=4)
entry.bind("<Return>", lambda _: search())

tk.Button(search_frame, text="Search", command=search, font=FONT_SMALL,
          bg=ACCENT, fg="white", relief="flat", padx=12, pady=4,
          cursor="hand2").pack(side="left", padx=(8, 0))

# ── Current weather card ──────────────────────────────────────────────────────
card = tk.Frame(root, bg=CARD_BG, padx=20, pady=16)
card.pack(fill="x", padx=20, pady=(0, 12))

city_label    = tk.Label(card, text="—", font=FONT_TITLE, bg=CARD_BG, fg=FG)
city_label.pack()
temp_label    = tk.Label(card, text="—", font=("Segoe UI", 40, "bold"),
                         bg=CARD_BG, fg=ACCENT)
temp_label.pack()
desc_label    = tk.Label(card, text="", font=FONT_SUB, bg=CARD_BG, fg=FG)
desc_label.pack()
humidity_label = tk.Label(card, text="", font=FONT_SMALL, bg=CARD_BG, fg=FG)
humidity_label.pack()
feels_label   = tk.Label(card, text="", font=FONT_SMALL, bg=CARD_BG, fg="#a0b8cc")
feels_label.pack()

# ── 5-day forecast table ──────────────────────────────────────────────────────
tk.Label(root, text="5-Day Forecast", font=("Segoe UI", 11, "bold"),
         bg=BG, fg=FG).pack(anchor="w", padx=22)

style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview", background=CARD_BG, foreground=FG,
                fieldbackground=CARD_BG, rowheight=26, font=FONT_SMALL)
style.configure("Treeview.Heading", background=ACCENT, foreground="white",
                font=("Segoe UI", 10, "bold"))
style.map("Treeview", background=[("selected", "#2e4a6a")])

cols = ("Date", "Min °C", "Max °C", "Humidity", "Description")
forecast_tree = ttk.Treeview(root, columns=cols, show="headings",
                              height=5, selectmode="none")
for col in cols:
    forecast_tree.heading(col, text=col)
    forecast_tree.column(col, width=130, anchor="center")
forecast_tree.pack(padx=20, pady=(4, 16))

root.mainloop()
