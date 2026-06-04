from urllib.parse import quote_plus
from langchain_community.utilities import SQLDatabase


def get_db_connection(credentials):
    """
        Takes a dictionary of credentials, constructs the appropriate database URI,
        and attempts to connect using LangChain's SQLDatabase.
        Returns the db instance if successful, or raises an Exception.
    """
    db_type = credentials.get("db_type")
    host = credentials.get("host")
    port = credentials.get("port")
    user = credentials.get("username")
    password = quote_plus(str(credentials.get("password")))
    dbname = credentials.get("database")

    # Dynamically select the correct SQLAlchemy driver scheme
    if db_type == "PostgreSQL":
        scheme = "postgresql+psycopg2"
    elif db_type == "MySQL":
        scheme = "mysql+pymysql"
    else:
        raise ValueError(f"Unsupported database type: {db_type}")

    # Construct the final dynamic URI string
    uri = f"{scheme}://{user}:{password}@{host}:{port}/{dbname}"

    try:
        db = SQLDatabase.from_uri(uri)
        return db
    except Exception as e:
        raise e