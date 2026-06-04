from urllib.parse import quote_plus
from langchain_community.utilities import SQLDatabase


def get_db_connection(credentials):
    """
        Takes a dictionary of credentials, constructs the PostgreSQL URI, 
        and attempts to connect using LangChain's SQLDatabase.
        Returns the db instance if successful, or raises an Exception.
    """
    host = credentials.get("host")
    port = credentials.get("port")
    user = credentials.get("username")
    # Safely handle special characters in passwords
    password = quote_plus(str(credentials.get("password")))
    dbname = credentials.get("database")

    uri = f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{dbname}"

    try:
        db = SQLDatabase.from_uri(uri)
        return db
    except Exception as e:
        raise e
