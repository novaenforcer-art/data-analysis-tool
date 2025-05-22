import streamlit as st
from dotenv import load_dotenv
from utils import query_agent

import utils.transport
import utils.session
st.title("Data Analysis Tool")
st.header("Upload your CSV file")

data = st.file_uploader("upload csv file", type="csv")

query = st.text_area("Enter yuur query")
button = st.button("Generate")

if button:
    answer = query_agent(data, query)
    st.write(answer)