import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, Tool
import wikipedia


# .env読み込み
load_dotenv(".env")
# LLM初期化
llm = ChatOpenAI(temperature=0, model=os.environ.get("MODEL"), openai_api_key=os.environ.get("OPENAI_API_KEY"))

# ツール定義
## capital取得ツール
def get_capital(city: str) -> str:
    capitals = {"Japan": "Tokyo", "France": "Paris", "USA": "Washington, D.C."}
    return capitals.get(city, "知らない国です")
## Wikipedia検索ツール
def wiki_search(query: str) -> str:
    try:
        return wikipedia.summary(query, sentences=2, auto_suggest=False)
    except Exception as e:
        return "情報が見つかりませんでした"

tools = [
    Tool(
        name="Wikipedia Search",
        func=wiki_search,
        description="Wikipediaでトピックの概要を検索します",
    )
]

# エージェント初期化
agent = initialize_agent(tools, llm, agent="zero-shot-react-description", verbose=True)

if __name__ == "__main__":
    question = input("質問をどうぞ: ")
    result = agent.run(question)
    print("エージェント:", result)