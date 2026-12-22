import streamlit as st
import requests

st.html("""
<style>
div[data-testid="stTextInput"] input {
    border: 1px solid #000000 !important;
}
</style>
""")
st.title("Weather Trend")
st.caption("Enter a city to find out its weather trend")
col1, col2 = st.columns([4,1])
city_name=col1.text_input("",label_visibility="collapsed")
button=col2.button("Get Weather")
if button:
    response3 = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=10&language=en&format=json")

    if "results" in response3.json():
        import numpy as np
        lat = response3.json()["results"][0]["latitude"]
        long = response3.json()["results"][0]["longitude"]
        forecast = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={long}&daily=temperature_2m_max&current=temperature_2m&past_days=3&forecast_days=3")
        past = forecast.json()["daily"]["temperature_2m_max"][:3]
        future = forecast.json()["daily"]["temperature_2m_max"][4:]
    
        past_avg = round(float(np.mean(past)))
        future_avg = round(float(np.mean(future)))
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
                    <div class="city">{city_name.title()}</div>
                    
                    <div class="row">
                    Past 3 days (avg high)
                    <div class="temp">{past_avg}°</div>
                    Next 2 days (avg high)
                    <div class="temp">{future_avg}°</div>
                    </div>
                    </div>
                                """)
    else:
        st.error("Not Found!")