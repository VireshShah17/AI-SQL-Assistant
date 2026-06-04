import json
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
        - Whenever ranking by amounts, metrics, or salaries, assume highest value deserves rank 1 (use DESC) unless specified otherwise.
        - Always prefer joining tables to select human-readable descriptor columns (like department names, product names, etc.) instead of displaying raw foreign key IDs, unless explicitly asked otherwise.
        
        Question: {input}
        SQLQuery:
    """

    prompt = PromptTemplate.from_template(template_text)

    chain = create_sql_query_chain(llm = groq_client, db = db, prompt = prompt)
    result = chain.invoke({"question": user_input})

    return clean_sql_query(result)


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


def execute_and_format_answer(question: str, sql_query: str, db) -> str:
    # 1. Execute the query using the LangChain database instance
    try:
        raw_data = db.run(sql_query)
    except Exception as e:
        return f"Database Execution Error: {e}"

    # 2. Initialize the Groq client
    groq_client = ChatGroq(
        api_key = SecretStr(GROQ_API_KEY), 
        model = "llama-3.1-8b-instant", 
        temperature = 0
    )

    # 3. Create a PromptTemplate for synthesis
    template_text = """
        You are an expert AI Data Analyst. Your task is to look at a user's question, 
        the SQL query that was written to answer it, and the raw data returned from the database, 
        then synthesize a clear, conversational, and natural language response.
        
        STRICT GUIDELINES:
        - Provide a conversational, accurate, and direct response to the original question.
        - Format numerical values properly (e.g., currency as $XX,XXX.XX, dates elegantly, percentages appropriately).
        - If the raw database result is empty, clearly state that no matching records were found.
        - DO NOT mention the internal technical implementation to the end user (e.g., do not say "The SQL query returned...", "Based on the table columns..."). Talk to the user as if you analyzed the data yourself.
        
        User Question: {question}
        SQL Query Run: {query}
        Raw Database Result: {result}
        
        Conversational Answer:
    """

    prompt = PromptTemplate.from_template(template_text)

    # 4. Chain the prompt and the LLM together using modern LCEL piping
    chain = prompt | groq_client

    # 5. Invoke the chain and return the clean text content
    try:
        response = chain.invoke({
            "question": question,
            "query": sql_query,
            "result": raw_data
        })

        content = response.content
        if isinstance(content, str):
            return content
        
        return json.dumps(content, indent = 2, default = str)
    except Exception as e:
        return f"Error generating natural language response: {e}"
