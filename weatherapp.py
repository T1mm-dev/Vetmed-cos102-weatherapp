import customtkinter as ctk
import requests


API_KEY = "1065c856a5ea32652b096e700407cd7e"


app = ctk.CTk()
app.title("Weather")
app.geometry("350x550")
app.resizable(False, False) 
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


search_frame = ctk.CTkFrame(app, fg_color="transparent")
search_frame.pack(pady=(20, 10), padx=20, fill="x")


search_entry = ctk.CTkEntry(
    search_frame, 
    placeholder_text="Enter city...", 
    width=220,
    height=40,
    corner_radius=20,
    font=("Arial", 14)
)
search_entry.pack(side="left", padx=(0, 10))


emoji_label = ctk.CTkLabel(app, text="🌍", font=("Arial", 80))
emoji_label.pack(pady=(20, 0))

temp_label = ctk.CTkLabel(app, text="--°C", font=("Arial", 65, "bold"))
temp_label.pack(pady=(0, 0))

city_label = ctk.CTkLabel(app, text="City Name", font=("Arial", 20, "bold"), text_color="gray")
city_label.pack(pady=(0, 5))

condition_label = ctk.CTkLabel(app, text="Weather Condition", font=("Arial", 16))
condition_label.pack(pady=(0, 20))


details_frame = ctk.CTkFrame(app, corner_radius=15, fg_color="#2b2b2b")
details_frame.pack(pady=10, padx=20, fill="x", ipady=15)


humidity_label = ctk.CTkLabel(details_frame, text="💧 Humidity: --%", font=("Arial", 14))
humidity_label.pack(side="left", expand=True)


wind_label = ctk.CTkLabel(details_frame, text="💨 Wind: -- m/s", font=("Arial", 14))
wind_label.pack(side="right", expand=True)


error_label = ctk.CTkLabel(app, text="", text_color="#ff5555", font=("Arial", 12))
error_label.pack(pady=10)



def get_weather_emoji(description):
    """Returns a simple emoji based on the weather text."""
    desc = description.lower()
    if "clear" in desc: return "☀️"
    if "cloud" in desc: return "☁️"
    if "rain" in desc: return "🌧️"
    if "drizzle" in desc: return "🌦️"
    if "snow" in desc: return "❄️"
    if "thunder" in desc: return "⛈️"
    return "🌡️"

def fetch_weather(event=None):
    """Gets data from OpenWeather API and updates the UI."""
    city = search_entry.get().strip()
    
    if not city:
        return
        
    
    error_label.configure(text="")

    # API connection URL (using metric for Celsius)
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        
        response = requests.get(url)
        data = response.json()

        if data.get("cod") == 200:
            
            temp = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            wind_speed = data["wind"]["speed"]
            condition = data["weather"][0]["description"].title()
            city_name = data["name"]
            
           
            city_label.configure(text=city_name)
            temp_label.configure(text=f"{round(temp)}°C")
            condition_label.configure(text=condition)
            humidity_label.configure(text=f"💧 Humidity: {humidity}%")
            wind_label.configure(text=f"💨 Wind: {wind_speed} m/s")
            
            
            emoji_label.configure(text=get_weather_emoji(condition))
            
        else:
            
            error_message = data.get("message", "Error finding city.")
            error_label.configure(text=error_message.capitalize())
            
    except Exception as e:
        
        error_label.configure(text="Network error. Check connection.")


app.bind('<Return>', fetch_weather)


search_btn = ctk.CTkButton(
    search_frame, 
    text="Search", 
    width=70, 
    height=40, 
    corner_radius=20,
    command=fetch_weather 
)
search_btn.pack(side="right")


app.mainloop()