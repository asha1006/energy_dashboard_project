import streamlit as st
import pandas as pd
from utils.auth import authenticate

# Session state for login
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

# Load Data
towers = pd.read_csv('data/towers.csv')
devices = pd.read_csv('data/devices.csv')

# Login Page
def login_page():
    st.title("🔐 Login to Energy Dashboard")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        if authenticate(username, password):
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Invalid credentials.")

# Dashboard Page
def dashboard():
    st.title("🏢 Energy Monitoring Dashboard")

    selected_tower = st.selectbox("🏙️ Select Tower", towers['tower_name'])
    tower_id = towers[towers['tower_name'] == selected_tower]['tower_id'].values[0]
    tower_rooms = devices[devices['tower_id'] == tower_id]['room_name'].unique()
    selected_room = st.selectbox("🚪 Select Room", tower_rooms)

    room_devices = devices[(devices['tower_id'] == tower_id) & (devices['room_name'] == selected_room)]

    for idx, row in room_devices.iterrows():
        with st.expander(f"🔌 {row['device_name']} ({row['room_name']})"):
            status = row['device_status']
            occupancy = row['occupancy_status']
            idle = f"{int(row['idle_time_minutes']//60)}:{int(row['idle_time_minutes']%60):02d}"
            monthly = row['energy_consumed_kWh'] * row['cost_per_kWh'] * (28 / (row['total_runtime_minutes'] / 60 / 24))
            yearly = row['energy_consumed_kWh'] * row['cost_per_kWh'] * (365 / (row['total_runtime_minutes'] / 60 / 24))

            st.markdown(f"""
            - 🪑 **Occupancy Status:** {occupancy}
            - 🔋 **Device Status:** {status.upper()}
            - ⚡ **Energy Consumed:** {row['energy_consumed_kWh']} kWh
            - 💸 **Monthly Cost:** ₹{monthly:.2f}
            - 💰 **Yearly Cost:** ₹{yearly:.2f}
            - 💤 **Idle Time:** {idle} hrs
            - ⏱ **Runtime:** {row['total_runtime_minutes']} mins
            """)

            # Recommendation message
            if occupancy == 'unoccupied' and status == 'on':
                st.warning("💡 Recommendation: Turn off the device to save energy.")

            # Control buttons for ON and OFF
            col1, col2 = st.columns(2)

            with col1:
                if st.button(f"Turn OFF {row['device_name']}", key=f"off_{idx}"):
                    devices.at[idx, 'device_status'] = 'off'
                    st.success(f"{row['device_name']} is now OFF 🔴")

            with col2:
                if st.button(f"Turn ON {row['device_name']}", key=f"on_{idx}"):
                    devices.at[idx, 'device_status'] = 'on'
                    st.success(f"{row['device_name']} is now ON 🟢")

# App Controller
if not st.session_state.logged_in:
    login_page()
else:
    dashboard()
