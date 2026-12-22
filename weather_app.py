import streamlit as st


pg = st.navigation([
    st.Page(
        "current.py",
        title="Current weather",
        
	),
    st.Page(
        "Hottest City.py",
        title="Hottest City",
	),
    st.Page(
			"forecast_weather.py",
			title="Forcast Weather",
	)
])
pg.run()