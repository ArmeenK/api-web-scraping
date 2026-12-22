import streamlit as st
import requests

st.html("""
<style>
div[data-testid="stTextInput"] input {
    border: 1px solid #000000 !important;
}
</style>
""")
st.title("Hottest City")
st.caption("Enter two or more cities, separated by commas, to see which one is the hottest right now.")
col1, col2 = st.columns([4,1])
city_names=col1.text_input("",label_visibility="collapsed")
button=col2.button("Get Weather")
if button:
    count = 0
    cities_s = city_names.strip()
    cities_list = cities_s.split(",")
    if len(cities_list) < 2 or city_names == "" :
        st.write("Enter atleast 2 cities")
    else:

        for city in cities_list:
            url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=10&language=en&format=json"
            response2 = requests.get(url)
            if "results" in response2.json():
                count += 1
        if count == len(cities_list):
            Temps_Obj = []
            class Temp:
                def __init__(self,city):
                    self.city=city
                    url = f"https://geocoding-api.open-meteo.com/v1/search?name={self.city}&count=10&language=en&format=json"
                    response2 = requests.get(url)
                    latitude = response2.json()["results"][0]["latitude"]
                    longitude = response2.json()["results"][0]["longitude"]
                    response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true")
                    self.temperature = (response.json()["current_weather"]["temperature"])

            for item in cities_list:
                Temps_Obj.append(Temp(item))
    
            hot = max(Temps_Obj, key=lambda city: city.temperature)
            st.html("""
                <style>
                .card { padding: 25px;
                border-radius: 30px; background: white; border: #E0E3EA;}
                .temp { font-size: 52px; font-weight: 800; }
                .row { display: flex; align-items: center; gap: 24px; }
                .city {font-size: 30px; font-weight: 500;}
                </style>
                    """)
            st.html(f"""
                <div class="card">
                <div class="city">{hot.city.title()}</div>
                Has more tempearture and its tempearture is
                <div class="row">
                <div class="temp">{hot.temperature}°</div>
                </div>
                </div>
                        """)
        else:
            st.error("Not Found!")