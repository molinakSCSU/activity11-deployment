import requests
import streamlit as st


st.set_page_config(page_title="House price estimator")
st.title("House price estimator")

vm_ip = st.secrets.get("VM_IP", "127.0.0.1")
api_url = f"http://{vm_ip}:8080/ia_estimate"

with st.form(key="my_form"):
    bedrooms = st.slider("Bedrooms", 0, 20, 3)
    bathrooms = st.slider("Bathrooms", 0, 10, 2)
    living_sqft = st.slider("Living space (sq. ft.)", 800, 5000, 1500)
    lot_size = st.slider("Lot size (sq. ft.)", 2000, 50000, 10000)
    submitted = st.form_submit_button(label="Estimate price")

if submitted:
    params = {
        "bedrooms": int(bedrooms),
        "bathrooms": int(bathrooms),
        "living_sqft": int(living_sqft),
        "lot_size": int(lot_size),
    }

    try:
        response = requests.get(api_url, params=params, timeout=20)
        response.raise_for_status()
        payload = response.json()
        estimate = payload["estimate_value"]
    except requests.RequestException as exc:
        st.error(f"Could not reach the backend API at {api_url}.")
        st.caption(str(exc))
    else:
        st.subheader("Estimated price:")
        st.text(f"${estimate:,.0f}")
