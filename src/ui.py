import streamlit as st


def render_sidebar_connection():
    """
        Renders the sidebar for database configuration.
        Updates session state directly when the connect button is clicked.
    """
    st.sidebar.header("Database Configuration")

    # Dropdown to select the database provider
    db_type = st.sidebar.selectbox("Database Type", options = ["PostgreSQL", "MySQL"])

    # Dynamically adjust the default port based on the database type
    default_port = "5432" if db_type == "PostgreSQL" else "3306"

    host = st.sidebar.text_input("Host", value = "localhost")
    port = st.sidebar.text_input("Port", value = default_port)
    username = st.sidebar.text_input("Username", value = "ai_agent")
    password = st.sidebar.text_input("Password", type = "password")
    database = st.sidebar.text_input("Database Name", value = "company_db")

    connect_button = st.sidebar.button("Connect")

    if connect_button:
        st.session_state["connect_requested"] = True
        st.session_state["db_credentials"] = {
            "db_type": db_type,
            "host": host,
            "port": port,
            "username": username,
            "password": password,
            "database": database,
        }