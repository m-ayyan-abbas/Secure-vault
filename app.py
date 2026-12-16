
import streamlit as st

st.set_page_config(
    page_title="SecureVault",
    page_icon="🔐",
    layout="wide"
)

st.title("🔐 SecureVault")
st.subheader("Your Personal Password Manager")

st.divider()

st.success("Welcome to SecureVault!")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Saved Passwords", "0")

with col2:
    st.metric("Security Status", "Protected")

with col3:
    st.metric("Password Generator", "Active")

st.divider()

st.header("Password Management")

website = st.text_input("Website Name")
username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Save Password"):
    if website and username and password:
        st.success("Details entered successfully!")
    else:
        st.warning("Please fill all fields.")

st.divider()

st.header("About SecureVault")
st.write(
    "SecureVault is a Python-based password manager "
    "designed to protect your saved credentials."
)
