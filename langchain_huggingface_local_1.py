"""
This module demonstrates how to use the `HuggingFacePipeline` class from the `langchain_huggingface` module
to interact with a Hugging Face models. See the `HuggingFacePipeline` class for more details.
For MacBooks since it uses MPS and PyTorch does not fully support GPUs on MacBook as it uses
Apple's Metal API. So we need to use the `device_map="auto"` to automatically use the GPU if available.
But it defaults to CPU.
"""

from langchain_huggingface import HuggingFacePipeline
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline

model_id = "gpt2"
model = AutoModelForCausalLM.from_pretrained(model_id)
tokenizer = AutoTokenizer.from_pretrained(model_id)

pipe = pipeline("text-generation", model=model, tokenizer=tokenizer, max_new_tokens=100)
hf = HuggingFacePipeline(pipeline=pipe)

hf.invoke("What is machine learning")

gpu_llm = HuggingFacePipeline.from_model_id(
    model_id="gpt2",
    task="text-generation",
    # device=0,  # replace with device_map="auto" to use the accelerate library. device=0,
    device_map="auto",  # replace with device_map="auto" to use the accelerate library. device=0,
    # device = "mps", # MPS support: The M3 Pro uses Apple's Metal API for GPU acceleration. PyTorch supports this through the 'mps' device. Not supported yet so CPU is only option
    pipeline_kwargs={"max_new_tokens": 100},
)

from langchain_core.prompts import PromptTemplate

template = """Question: {question}

Answer: Let's think step by step."""
prompt = PromptTemplate.from_template(template)

chain = prompt | gpu_llm

question = "What is artificial intelligence?"
print(chain.invoke({"question": question}))
