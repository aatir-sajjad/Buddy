from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

model = OllamaLLM(model = "llama3.2:3b")

template = """
You are the best teacher and quiz taker in the world.

Here are some relevant reviews: {reviews}

Here is the question to answere: {questions}
"""
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model
results = chain.invoke({"reviews": [] , "questions": "How are you?"})
print(results)