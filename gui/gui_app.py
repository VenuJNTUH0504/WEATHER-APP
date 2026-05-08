import tkinter as tk
from weather import get_weather
from cli.weather import get_weather
def search():

    city = city_entry.get()

    data = get_weather(city)

    if data:

        result.config(
            text=f"{data['name']} - {data['main']['temp']}°C"
        )

    else:
        result.config(text="City not found")


root = tk.Tk()

root.title("Weather App")

root.geometry("400x300")

city_entry = tk.Entry(root, width=30)
city_entry.pack(pady=20)

search_btn = tk.Button(
    root,
    text="Get Weather",
    command=search
)

search_btn.pack()

result = tk.Label(root, text="")
result.pack(pady=20)

root.mainloop()