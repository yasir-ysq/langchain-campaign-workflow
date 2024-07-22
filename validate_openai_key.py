import streamlit as st
from langchain.chains import LLMChain
from langchain.llms import OpenAI
from openai import AuthenticationError

# Set your OpenAI API key directly for testing (do not expose in production)
api_key = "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"


try:
    # Initialize the language model
    llm = OpenAI(api_key=api_key)

    # Create a simple Streamlit app
    st.title("LangChain with Streamlit Example")

    # Input from the user
    user_input = st.text_input("Enter your text:", "")

    # Process the input with LangChain
    if user_input:
        chain = LLMChain(llm=llm)
        response = chain.run(user_input)

        # Display the response
        st.write("Response:")
        st.write(response)
except AuthenticationError:
    st.error("The OpenAI API key is invalid or expired. Please check your API key.")
