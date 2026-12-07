
import tkinter as tk
from tkinter import messagebox
import requests
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
API_KEY = os.getenv("API_KEY")

# Weather API URL
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


# Function to get weather information
def get_weather():

    city = city_entry.get().strip()

    # Check empty city name
    if city == "":
        messagebox.showwarning(
            "Input Error",
            "Please enter a city name!"
        )
        return

    # Check API key
    if not API_KEY:
        messagebox.showerror(
            "API Error",
            "API key not found. Check your .env file."
        )
        return

    # API parameters
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        status_label.config(text="Fetching weather...")
        root.update_idletasks()

        # Send request to API
        response = requests.get(
            BASE_URL,
            params=params,
            timeout=10
        )

        # Check for HTTP errors
        response.raise_for_status()

        # Convert response into JSON
        data = response.json()

        # Extract weather details
        city_name = data["name"]
        country = data["sys"]["country"]

        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        temp_min = data["main"]["temp_min"]
        temp_max = data["main"]["temp_max"]

        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]

        weather = data["weather"][0]["description"]
        wind_speed = data["wind"]["speed"]

        # Display city name
        city_label.config(
            text=f"{city_name}, {country}"
        )

        # Display temperature
        temp_label.config(
            text=f"{temperature:.1f}°C"
        )

        # Display weather condition
        weather_label.config(
            text=weather.title()
        )

        # Display remaining details
        feels_label.config(
            text=f"Feels Like: {feels_like:.1f}°C"
        )

        minmax_label.config(
            text=f"Min: {temp_min:.1f}°C  |  Max: {temp_max:.1f}°C"
        )

        humidity_label.config(
            text=f"Humidity: {humidity}%"
        )

        wind_label.config(
            text=f"Wind Speed: {wind_speed} m/s"
        )

        pressure_label.config(
            text=f"Pressure: {pressure} hPa"
        )

        status_label.config(
            text="Weather data updated successfully!"
        )

    except requests.exceptions.HTTPError:
        status_label.config(text="Unable to fetch weather.")

        if response.status_code == 404:
            messagebox.showerror(
                "City Not Found",
                "Please enter a valid city name."
            )

        elif response.status_code == 401:
            messagebox.showerror(
                "API Error",
                "Invalid or inactive API key."
            )

        elif response.status_code == 429:
            messagebox.showerror(
                "API Error",
                "API request limit reached."
            )

        else:
            messagebox.showerror(
                "Error",
                f"HTTP Error: {response.status_code}"
            )

    except requests.exceptions.Timeout:
        status_label.config(text="Request timed out.")
        messagebox.showerror(
            "Timeout",
            "The server took too long to respond."
        )

    except requests.exceptions.RequestException:
        status_label.config(text="Connection failed.")
        messagebox.showerror(
            "Network Error",
            "Please check your internet connection."
        )

    except (KeyError, IndexError, ValueError):
        status_label.config(text="Invalid weather data.")
        messagebox.showerror(
            "Data Error",
            "Unable to read weather information."
        )


# Create main window
root = tk.Tk()
root.title("Weather Forecast Application")
root.geometry("480x620")
root.resizable(False, False)
root.configure(bg="#EAF2FA")


# Heading
heading = tk.Label(
    root,
    text="WEATHER FORECAST",
    font=("Arial", 22, "bold"),
    bg="#183B64",
    fg="white",
    pady=20
)
heading.pack(fill="x")


# Search section
search_frame = tk.Frame(
    root,
    bg="#EAF2FA",
    pady=20
)
search_frame.pack()

tk.Label(
    search_frame,
    text="Enter City Name",
    font=("Arial", 12, "bold"),
    bg="#EAF2FA"
).pack(pady=5)


# City entry box
city_entry = tk.Entry(
    search_frame,
    font=("Arial", 14),
    width=25,
    justify="center"
)
city_entry.pack(pady=8)


# Search button
search_button = tk.Button(
    search_frame,
    text="Search Weather",
    font=("Arial", 12, "bold"),
    bg="#2369AC",
    fg="white",
    activebackground="#174B7C",
    activeforeground="white",
    command=get_weather,
    padx=15,
    pady=8,
    cursor="hand2"
)
search_button.pack(pady=8)


# Weather information section
weather_frame = tk.Frame(
    root,
    bg="white",
    padx=20,
    pady=15
)
weather_frame.pack(padx=25, fill="both", expand=True)


# City name
city_label = tk.Label(
    weather_frame,
    text="City Name",
    font=("Arial", 19, "bold"),
    bg="white",
    fg="#183B64"
)
city_label.pack(pady=5)


# Temperature
temp_label = tk.Label(
    weather_frame,
    text="--°C",
    font=("Arial", 36, "bold"),
    bg="white",
    fg="#2369AC"
)
temp_label.pack(pady=5)


# Weather condition
weather_label = tk.Label(
    weather_frame,
    text="Weather Condition",
    font=("Arial", 15),
    bg="white"
)
weather_label.pack(pady=5)


# Other weather details
feels_label = tk.Label(
    weather_frame,
    text="Feels Like: --°C",
    font=("Arial", 12),
    bg="white"
)
feels_label.pack(pady=5)

minmax_label = tk.Label(
    weather_frame,
    text="Min: --°C | Max: --°C",
    font=("Arial", 12),
    bg="white"
)
minmax_label.pack(pady=5)

humidity_label = tk.Label(
    weather_frame,
    text="Humidity: --%",
    font=("Arial", 12),
    bg="white"
)
humidity_label.pack(pady=5)

wind_label = tk.Label(
    weather_frame,
    text="Wind Speed: -- m/s",
    font=("Arial", 12),
    bg="white"
)
wind_label.pack(pady=5)

pressure_label = tk.Label(
    weather_frame,
    text="Pressure: -- hPa",
    font=("Arial", 12),
    bg="white"
)
pressure_label.pack(pady=5)


# Status message
status_label = tk.Label(
    root,
    text="Enter a city to check its weather.",
    font=("Arial", 9),
    bg="#EAF2FA",
    fg="#183B64",
    pady=10
)
status_label.pack()


# Press Enter to search
city_entry.bind("<Return>", lambda event: get_weather())


# Start the application
root.mainloop()
