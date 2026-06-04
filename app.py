import streamlit as st
from src.ui import render_sidebar_connection
from src.database import get_db_connection


# Page Configuration
st.set_page_config(page_title = "AI SQL Assistant", page_icon = "🤖", layout = "wide")
st.title("AI SQL Assistant with LangChain 🦜🔗")

# 1. Render the sidebar (This handles the UI and updates session state on click)
render_sidebar_connection()

# 2. Handle the Database Connection Logic
# We only attempt to connect if the button was explicitly clicked
if st.session_state.get("connect_requested"):
    credentials = st.session_state.get("db_credentials")
    
    try:
        # Show a spinner in the sidebar while connecting
        with st.sidebar.status("Connecting to database..."):
            db = get_db_connection(credentials)
            
            # Store the active connection in session state
            st.session_state["db_instance"] = db
            
            # Reset the request flag so we don't reconnect on every UI interaction
            st.session_state["connect_requested"] = False
            
        st.sidebar.success("Successfully connected!")
        
    except Exception as e:
        st.sidebar.error(f"Connection failed: {e}")
        # Reset the flag on failure so the user can try again
        st.session_state["connect_requested"] = False

# 3. Main Interface Logic
# If we have a successful connection stored, show the main dashboard
if "db_instance" in st.session_state:
    db = st.session_state["db_instance"]
    
    st.success("Database connection active. AI agent is ready to query!")
    
    # Let's prove it works by fetching the tables dynamically
    with st.expander("View Connected Schema Tables"):
        tables = db.get_usable_table_names()
        if tables:
            st.write(tables)
        else:
            st.warning("Connected, but no tables found in the database.")
            
    st.info("Chat interface coming soon in our next sprint!")

else:
    st.info("👈 Please configure your PostgreSQL credentials in the sidebar to begin.")
