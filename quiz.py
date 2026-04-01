from langchain_openai import OpenAI

llm = OpenAI(api_key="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")

def generate_quiz(text):
    prompt = f"""
    Create 5 MCQs with answers:
    {text[:2000]}
    """
    return llm(prompt)