from langchain_google_genai import ChatGoogleGenerativeAI

from config.settings import GEMINI_MODEL, GOOGLE_API_KEY


def get_llm():
    """Return the Gemini chat model shared by all agents."""
    return ChatGoogleGenerativeAI(
        model=GEMINI_MODEL,
        api_key=GOOGLE_API_KEY,
        max_retries=2,
    )


if __name__ == "__main__":
    response = get_llm().invoke("Say hello in one sentence.")
    print(response.text)