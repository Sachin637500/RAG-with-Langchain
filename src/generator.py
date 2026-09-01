from langchain_ollama import ChatOllama


llm = ChatOllama(
    model="gemma3:1b", #i am now running this project on local LLM but you can put your API key by reffering .env file
    temperature=0
)


def generate_answer(query, context):

    prompt = f"""
You are a helpful question-answering assistant.

Answer the user's question using only the provided context.

If the answer cannot be found in the context, say:
"I don't know based on the provided documents."

Context:
{context}

Question:
{query}

Answer:
"""

    response = llm.invoke(prompt)

    return response.content
