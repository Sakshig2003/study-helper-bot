from langchain_openai import OpenAI

llm = OpenAI(api_key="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")


llm = ChatOpenAI(model="gpt-3.5-turbo")

def summarize(text):
    prompt = f"Summarize clearly:\n{text[:3000]}"
    response = llm.invoke(prompt)
    return response.content


def extract_topics(text):
    prompt = f"Extract key topics:\n{text[:3000]}"
    response = llm.invoke(prompt)
    return response.content