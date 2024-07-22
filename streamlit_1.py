import streamlit as st
from langchain import OpenAI

# Set the page configuration
st.set_page_config(page_title="LangChain Streamlit App")

# Initialize the LangChain language model
model = OpenAI(api_key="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")


# Define a function to get the model response
def get_model_response(prompt):
    # Using the LangChain interface to get a response from the model
    response = model.generate([prompt], max_tokens=150)
    return response["choices"][0]["text"]


# Streamlit app layout
st.title("LangChain with Streamlit Example")

# Input area for the user prompt
user_input = st.text_area("Enter your text here:")

# Button to generate response
if st.button("Generate Response"):
    if user_input:
        # Get the response from the language model
        response = get_model_response(user_input)
        # Display the response
        st.text_area("Model Response:", response, height=200)
    else:
        st.warning("Please enter some text to generate a response.")

# Sidebar content
st.sidebar.markdown("# LangChain Streamlit App")
