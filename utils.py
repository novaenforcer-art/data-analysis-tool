from langchain_experimental.agents import create_pandas_dataframe_agent
import pandas as pd
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os 

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

def query_agent(data, query):
    df = pd.read_csv(data)

    llm = ChatGroq(
        model_name="llama-3.1-8b-instant",
        groq_api_key=api_key
    )

    agent = create_pandas_dataframe_agent(llm, df, verbose=True, allow_dangerous_code=True)    

    return agent.run(query)