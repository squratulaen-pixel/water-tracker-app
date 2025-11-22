import streamlit as st

# Title
st.title("💧 Water Tracker App")

# Ask for user name
user_name = st.text_input("Enter your name:")

# Initialize session state for glasses
if "glasses" not in st.session_state:
    st.session_state.glasses = 0

# Button to log a glass
if st.button("I drank 1 glass of water"):
    st.session_state.glasses += 1

# Display stars
st.write("Your stars:")
st.write("🌟" * st.session_state.glasses)

# Show total glasses
st.write(f"Total glasses today: {st.session_state.glasses}")
