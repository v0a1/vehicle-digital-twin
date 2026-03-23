import streamlit as st
from vehicle import Vehicle
from controller import PIDController
import time
import plotly.graph_objects as go

st.set_page_config(page_title="Vehicle Dashboard", layout="wide")

st.title("🚗 Vehicle Digital Twin Dashboard")

# Initialize session state
if "car" not in st.session_state:
    st.session_state.car = Vehicle()
    st.session_state.pid = PIDController(0.5, 0.05, 0.1)
    st.session_state.speed_history = []
    st.session_state.running = False

car = st.session_state.car
pid = st.session_state.pid

# ------------------- BUTTONS -------------------

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("▶ Start"):
        st.session_state.running = True

with col2:
    if st.button("⏹ Stop"):
        st.session_state.running = False

with col3:
    if st.button("🔄 Reset"):
        st.session_state.car = Vehicle()
        st.session_state.speed_history = []

# ------------------- CONTROLS -------------------

mode = st.selectbox("Mode", ["Manual", "Cruise"])

target_speed = st.slider("Target Speed (m/s)", 0, 30, 20)
throttle_input = st.slider("Throttle", 0.0, 1.0, 0.5)
brake_input = st.slider("Brake", 0.0, 1.0, 0.0)

# ------------------- SIMULATION -------------------

dt = 0.1

if st.session_state.running:

    if mode == "Cruise":
        throttle = pid.compute(target_speed, car.speed, dt)
        throttle = max(0, min(throttle, 1))
        brake = 0.0
    else:
        throttle = throttle_input
        brake = brake_input

    car.update(throttle, brake, dt)
    st.session_state.speed_history.append(car.speed)

# ------------------- SPEEDOMETER -------------------

fig = go.Figure(go.Indicator(
    mode="gauge+number",
    value=car.speed,
    title={'text': "Speed (m/s)"},
    gauge={
        'axis': {'range': [0, 30]},
        'bar': {'color': "darkblue"},
        'steps': [
            {'range': [0, 10], 'color': "lightgreen"},
            {'range': [10, 20], 'color': "yellow"},
            {'range': [20, 30], 'color': "red"},
        ],
    }
))

st.plotly_chart(fig, use_container_width=True)

# ------------------- GRAPH -------------------

st.line_chart(st.session_state.speed_history)

# ------------------- AUTO REFRESH -------------------

time.sleep(0.1)
st.rerun()