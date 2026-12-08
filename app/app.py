"""
app.py - the Streamlit entry point (dashboard) that connects everything:
    db.py -> schema.py -> users.py / records.py -> login_form.py -> app.py

Run with:  streamlit run app.py
"""

import streamlit as st

from login_form import current_user, is_logged_in, login_form, logout_button
from records import RecordService   # <-- connector to records.py
from schema import create_tables    # <-- connector to schema.py
from users import UserService       # <-- connector to users.py

st.set_page_config(page_title="My Dashboard", layout="wide")

create_tables()  # safe to call every run (CREATE TABLE IF NOT EXISTS)
users = UserService()
records = RecordService()


def dashboard_page():
    user = current_user()
    st.sidebar.write(f"Logged in as **{user.username}**")
    with st.sidebar:
        logout_button()

    st.title("Data Dashboard")

    uploaded = st.file_uploader("Upload a CSV (category, label, value)", type="csv")
    if uploaded is not None and st.button("Import into database"):
        try:
            st.success(f"Imported {records.import_csv(uploaded)} rows.")
        except ValueError as err:
            st.error(str(err))

    data = records.get_all()
    if data.empty:
        st.info("No data yet. Upload a CSV to get started.")
        return

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Records")
        st.dataframe(data, use_container_width=True)
    with col2:
        st.subheader("Total value by category")
        summary = records.summary_by_category()
        st.bar_chart(summary.set_index("category")["sum"])
        st.dataframe(summary, use_container_width=True)


if is_logged_in():
    dashboard_page()
else:
    login_form(users)