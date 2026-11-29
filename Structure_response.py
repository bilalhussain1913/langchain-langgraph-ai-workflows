from langchain_ollama import ChatOllama
from pydantic import BaseModel
from typing import Literal

model = ChatOllama(model = "llama3.2:3b", temperature=0.5)

class Structure_res(BaseModel):
    review: Literal["positive", "nagetive", "neutral"]

llm_with_structure = model.with_structured_output(Structure_res)
story = """Ali was a kind and honest boy who always helped others.
His friend Bilal was selfish and liked to lie to people.
One day, Ali found a lost wallet and returned it to its owner.
Bilal laughed at Ali and kept the money he had found.
In the end, Ali earned everyone's respect, while Bilal lost his friends"""
prompt = f"find the character of Bilal in story: {story}"
respone = llm_with_structure.invoke(prompt)
print(respone.review)

