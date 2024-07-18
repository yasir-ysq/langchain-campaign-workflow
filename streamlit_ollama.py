import streamlit as st
from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate

# Define the prompt template
prompt_template = PromptTemplate(
    input_variables=["question"],
    template="Q: {question}\nA:"
)

# Initialize the Ollama language model
llm = Ollama(model="llama3")  # Adjust the model name as necessary

# Create a function to generate the response
def generate_response(question):
    prompt = prompt_template.format(question=question)
    response = llm.invoke(prompt)
    return response

# Streamlit app
st.title("Question Answering with Ollama")

question = st.text_input("Enter your question:")

if st.button("Get Answer"):
    if question:
        response = generate_response(question)
        st.write("Answer:", response)
    else:
        st.write("Please enter a question.")
