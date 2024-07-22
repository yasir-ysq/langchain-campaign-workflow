from langchain_huggingface import HuggingFaceEndpoint
import os

sec_key = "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"
os.environ["HUGGINGFACEHUB_API_TOKEN"] = sec_key

repo_id = "mistralai/Mistral-7B-Instruct-v0.2"
llm = HuggingFaceEndpoint(
    repo_id=repo_id, max_length=128, temperature=0.7, token=sec_key
)

print(llm.invoke("What is machine learning"))

repo_id = "mistralai/Mistral-7B-Instruct-v0.3"
llm = HuggingFaceEndpoint(
    repo_id=repo_id, max_length=128, temperature=0.7, token=sec_key
)

print(llm.invoke("What is Genertaive AI"))

from langchain import PromptTemplate, LLMChain

question = "Who won the Cricket World Cup in the year 1992?"
template = """Question: {question}
Answer: Let's think step by step."""
prompt = PromptTemplate(template=template, input_variables=["question"])
print(prompt)

llm_chain = LLMChain(llm=llm, prompt=prompt)
print(llm_chain.invoke(question))
