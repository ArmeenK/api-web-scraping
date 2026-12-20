import streamlit as st
import requests
W_Codes = {
	0: "Clear sky",
	1: "Mainly clear",
	2: "Partly cloudy",
	3: "Overcast",
	45: "Fog",
	48: "Depositing rime fog",
	51: "Light drizzle",
	53: "Moderate drizzle",
	55: "Dense drizzle",
	56: "Light freezing drizzle",
	57: "Dense freezing drizzle",
	61: "Slight rain",
	63: "Moderate rain",
	65: "Heavy rain",
	66: "Light freezing rain",
	67: "Heavy freezing rain",
	71: "Slight snowfall",
	73: "Moderate snowfall",
	75: "Heavy snowfall",
	77: "Snow grains",
	80: "Slight rain showers",
	81: "Moderate rain showers",
	82: "Violent rain showers",
	85: "Slight snow showers",
	86: "Heavy snow showers",
	95: "Thunderstorm",
	96: "Thunderstorm with slight hail",
	97: "Heavy thunderstorm",
	99: "Thunderstorm with heavy hail"
}
st.html("""
<style>
div[data-testid="stTextInput"] input {
    border: 1px solid #000000 !important;
}
</style>
""")
st.title("Current Weather")
st.sidebar.header("Weather Explorer")
st.sidebar.caption("Your weather desk")
st.caption("Search a city to view a clear, at-a-glance weather snapshot.")
col1, col2 = st.columns([4,1])
city_name=col1.text_input("",label_visibility="collapsed")
button=col2.button("Get Weather")
if button:
    #Current Temperature
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=10&language=en&format=json"
    response2 = requests.get(url)
    if "results" in response2.json():
        city_name = city_name.strip().title()
        latitude = response2.json()["results"][0]["latitude"]
        longitude = response2.json()["results"][0]["longitude"]
        response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true")
        temperature = response.json()["current_weather"]["temperature"]
        windspeed = response.json()["current_weather"]["windspeed"]
        if response.json()["current_weather"]["weathercode"] in W_Codes:
            description = W_Codes[response.json()["current_weather"]["weathercode"]]
            st.html("""
					<style>
					.card { position: relative; overflow: hidden; padding: 25px; color: white;
        			border-radius: 30px; background: linear-gradient(135deg, #1E7AE6, #4FB0F5); }
					.card::after { content: ""; position: absolute; top: -60px; right: -20px;
               		width: 200px; height: 200px; border-radius: 50%;
               		background: rgba(255, 255, 255, 0.2); }
					.temp { font-size: 52px; font-weight: 800; }
                    .row { display: flex; align-items: center; gap: 24px; }
					.label { font-size: 12px; font-weight: 700; letter-spacing: 1px; }
					.value { font-size: 16px; font-weight: 700; }
                    .city {font-size: 30px; font-weight: 500;}
					</style>
				""")
            st.html(f"""
						<div class="card">
    					RIGHT NOW <br>
    					<div class="city">{city_name}</div>
    					{description}
    					<div class="row">
        				<div class="temp">{temperature}°</div>
        				<div>
            			<div class="label">WIND</div>
            			<div class="value">{windspeed} km/h</div>
        				</div>
    					</div>
						</div>
					""")
        else:
            description = "Unknown"
            st.write(description)
    else:
        st.error("Not Found")