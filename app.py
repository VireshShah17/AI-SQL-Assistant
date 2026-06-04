import streamlit as st
from src.ui import render_sidebar_connection
from src.database import get_db_connection
from src.agent import generate_sql_query, execute_and_format_answer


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
            
    # --- CHAT INTERFACE IMPLEMENTATION ---
    st.write("---")
    st.subheader("Chat with your Database")

    # Initialize chat history in session state if it doesn't exist
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display past chat messages from history on app rerun
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            # If the assistant message contains an associated SQL query, render it
            if "sql" in message and message["sql"]:
                with st.expander("View Executed SQL Query"):
                    st.code(message["sql"], language = "sql")

    # Accept dynamic user input
    if user_query := st.chat_input("Ask a question about your data (e.g., 'Rank employees by salary inside each department')"):
        
        # Display user message in chat message container
        with st.chat_message("user"):
            st.markdown(user_query)
        
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": user_query})

        # Generate assistant response
        with st.chat_message("assistant"):
            # Step A: Generate the raw SQL text via Groq
            with st.spinner("Analyzing schema and generating SQL query..."):
                generated_sql = generate_sql_query(user_query, db)
            
            # Render the SQL immediately so the user can audit what the model is thinking
            with st.expander("View Executed SQL Query", expanded = True):
                st.code(generated_sql, language = "sql")
            
            # Step B: Run query against Postgres and synthesize natural text answer
            with st.spinner("Running query and synthesizing results..."):
                final_answer = execute_and_format_answer(user_query, generated_sql, db)
                st.markdown(final_answer)
        
        # Add complete assistant payload to session history
        st.session_state.messages.append({
            "role": "assistant", 
            "content": final_answer, 
            "sql": generated_sql
        })

else:
    st.info("👈 Please configure your PostgreSQL/MySQL credentials in the sidebar to begin.")
