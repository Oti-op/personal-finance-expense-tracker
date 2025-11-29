import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

try:
    response = requests.get(f"{API_URL}/expense/")
    response.raise_for_status()
    expenses = response.json()
    if expenses:
        st.table(expenses)
    else:
        st.info("No expenses found.")
except requests.exceptions.RequestException as e:
    print("Error connecting to API:", e)
