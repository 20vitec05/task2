from langchain_openrouter import ChatOpenRouter
from pathlib import Path


def pipeline(news: str) -> str:
    system_prompt = Path("src/prompt.txt").read_text(encoding="utf-8")
    messages = format_message(news, system_prompt)
    model = set_model()
    ai_msg = model.invoke(messages).content
    return format_answ(ai_msg)


def format_message(user_message: str, system_prompt: str) -> list[tuple]:
    messages = []
    messages.append(("system", system_prompt))
    messages.append(("human", user_message))
    return messages


def set_model():
    return ChatOpenRouter(
    model="qwen/qwen3.6-flash",
    temperature=0.2,
    max_tokens=1024,
    max_retries=2,
    )


def format_answ(text: str) -> str:
    return text.replace("`", "")