import tkinter as tk
from tkinter import messagebox
import requests
from PIL import Image, ImageTk
from io import BytesIO

API_KEY = "c8b2e6e220cf10ff51fb99bd7cd37746"  # Your OpenWeatherMap API key

def get_weather():
    city = city_entry.get()
    if not city:
        messagebox.showwarning("Warning", "Please enter a city name")
        return

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    try:
        response = requests.get(url)
        data = response.json()

        if data["cod"] != 200:
            result_label.config(text=f"City not found: {city}")
            icon_label.config(image='')
        else:
            temp = data["main"]["temp"]
            weather = data["weather"][0]["description"].title()
            humidity = data["main"]["humidity"]
            wind_speed = data["wind"]["speed"]
            icon_code = data["weather"][0]["icon"]

            # Display icon
            icon_url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"
            icon_response = requests.get(icon_url)
            img_data = icon_response.content
            img = Image.open(BytesIO(img_data))
            img = img.resize((100, 100))
            photo = ImageTk.PhotoImage(img)
            icon_label.config(image=photo)
            icon_label.image = photo

            # Correctly formatted f-string
            result_label.config(
                text=(
                    f"City: {city}\n"
                    f"Temperature: {temp}°C\n"
                    f"Weather: {weather}\n"
                    f"Humidity: {humidity}%\n"
                    f"Wind speed: {wind_speed} m/s"
                )
            )
    except Exception as e:
        result_label.config(text="Error fetching data")
        icon_label.config(image='')

# GUI setup
root = tk.Tk()
root.title("Weather App")
root.geometry("400x350")
root.configure(bg="#add8e6")  # light blue background

tk.Label(root, text="Enter City Name:", font=("Arial", 12), bg="#add8e6").pack(pady=10)
city_entry = tk.Entry(root, width=30)
city_entry.pack(pady=5)

tk.Button(root, text="Get Weather", command=get_weather).pack(pady=10)

icon_label = tk.Label(root, bg="#add8e6")
icon_label.pack()

result_label = tk.Label(root, text="", font=("Arial", 11), bg="#add8e6")
result_label.pack(pady=10)

root.mainloop()
