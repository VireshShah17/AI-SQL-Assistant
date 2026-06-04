import streamlit as st


def render_sidebar_connection():
    """
        Renders the sidebar for database configuration.
        Returns a dictionary of credentials if the user clicks 'Connect', else None.
    """
    st.sidebar.header("Database Configuration")

    host = st.sidebar.text_input("Host", value = "localhost")
    port = st.sidebar.text_input("Port", value = "5432")
    username = st.sidebar.text_input("Username", value = "ai_agent")
    password = st.sidebar.text_input("Password", type = "password")
    database = st.sidebar.text_input("Database Name", value = "company_db")

    connect_button = st.sidebar.button("Connect")

    # If the user clicks connect, we flag that a connection request was made
    if connect_button:
        st.session_state["connect_requested"] = True
        st.session_state["db_credentials"] = {
            "host": host,
            "port": port,
            "username": username,
            "password": password,
            "database": database,
        }

    return None
