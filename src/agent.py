import os
from pydantic import SecretStr
from langchain_groq import ChatGroq
from langchain_classic.chains import create_sql_query_chain
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv


# Load the environment variables from the .env file
load_dotenv()
try:
    GROQ_API_KEY = os.environ["GROQ_API_KEY"]
except KeyError:
    raise ValueError("GROQ_API_KEY is not set in the environment variables.")


def generate_sql_query(user_input, db):
    # Initialize the Groq client with the API key and desired model parameters
    groq_client = ChatGroq(
        api_key = SecretStr(GROQ_API_KEY), model = "llama-3.1-8b-instant", temperature = 0
    )

    template_text = """
        Given an input question, first create a syntactically correct {dialect} query to run.
        
        CRITICAL INSTRUCTIONS:
        - Whenever ranking, ordering, or complex aggregations are requested, you MUST prioritize using Window Functions (like DENSE_RANK(), RANK(), ROW_NUMBER()) and Common Table Expressions (CTEs).
        - Limit the results to {top_k} unless the user specifies otherwise.
        - Only use the following tables: {table_info}.
        - Return ONLY the SQL query. No explanations, no markdown formatting.
        
        Question: {question}
        SQLQuery:
    """

    prompt = PromptTemplate.from_template(template_text)

    chain = create_sql_query_chain(llm = groq_client, db = db, prompt = prompt)
    result = chain.invoke({"question": user_input})

    return result


def clean_sql_query(raw_query: str) -> str:
    """
        Removes markdown formatting (```sql ... ```) from the LLM output.
    """
    cleaned = raw_query.strip()

    if cleaned.startswith("```sql"):
        cleaned = cleaned[6:]

    if cleaned.startswith("```"):
        cleaned = cleaned[3:]

    if cleaned.endswith("```"):
        cleaned = cleaned[:-3]

    return cleaned.strip()
