# First Trial

## 🧠 目標

LangChainを使って、ローカル環境で動くAIエージェントを作る

シンプルな「質問応答エージェント」から始める

## 📦 Step 1：環境構築

まずは開発環境を整えます。
（Pythonがインストールされている前提）

# プロジェクトフォルダ作成

```shell
mkdir my_langchain_agent
cd my_langchain_agent
```

# 仮想環境を作成

```shell
python -m venv venv
source venv/bin/activate
```
# 必要なライブラリをインストール
```shell
pip install langchain openai python-dotenv
```

補足：

.envファイルを使ってAPIキーを安全に管理します。
```shell
touch .env
```
ファイルに記載
```text
OPENAI_API_KEY="sk-xxxxx"
```

##　🤖 Step 2：最小のエージェントを作る

LangChainには **「エージェント」**という概念があり、
LLM（大規模言語モデル）が「ツール（関数）」を呼び出してタスクを実行します。

まずは超シンプルに、LLMに質問して答えてもらうだけのエージェントを作ります。
```python
agent.py：

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, Tool
```

### .env読み込み

```python
load_dotenv()

llm = ChatOpenAI(model="gpt-4o", temperature=0)
```

### テスト用の簡単なツール
```python
def get_capital(city: str) -> str:
    capitals = {"Japan": "Tokyo", "France": "Paris", "USA": "Washington, D.C."}
    return capitals.get(city, "知らない国です")

tools = [
    Tool(
        name="Capital Finder",
        func=get_capital,
        description="国名を渡すと首都を返します",
    )
]
```

### エージェント初期化
```python
agent = initialize_agent(tools, llm, agent="zero-shot-react-description", verbose=True)

# ユーザーから質問
question = input("質問をどうぞ: ")
result = agent.run(question)
print("エージェント:", result)
```

## 🧪 Step 3：動作確認

```
python agent.py
```

質問例：「日本の首都はどこですか？」

エージェントが Capital Finder ツールを使って答えてくれれば成功です。

## ⚡ Step 4：ローカルWebアプリ化（任意）

コマンドラインだけでは寂しいので、簡単なWeb UIをつけます。
ここでは Streamlit を使います。

### streamlitとは

Streamlitとは、Pythonでデータ分析結果の可視化アプリや機械学習アプリを簡単に作成できるオープンソースのフレームワークです。HTMLやCSSなどのフロントエンドの知識が不要で、Pythonのコードを書くだけで、ボタンやスライダーなどのインタラクティブな要素を組み込んだWebアプリケーションを迅速に構築し、共有できます。特に、データサイエンスや機械学習の分野で、ダッシュボードやレポート作成、モデルのデモに活用されています


### 準備

```shell
pip install streamlit
```

### app.py：

```python
import streamlit as st
from agent import agent

st.title("LangChain AI Agent")

user_input = st.text_input("質問を入力してください")

if st.button("送信") and user_input:
    result = agent.run(user_input)
    st.write("エージェントの回答:", result)
```

### 実行：
```shell
streamlit run app.py
```

## 📌 Step 5：拡張のアイデア

Google検索やファイル読み込みなど「ツール」を追加する

メモリ（会話履歴）を持たせて文脈を理解させる

AgentExecutorを使って複数ステップの推論をさせる

# Wikipediaを読み込めるようにする

「Wikipedia検索ツール」だけに絞った改修例をお見せします。

### ✅ 改修版 agent.py
```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, Tool
import wikipedia

# .env読み込み
load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# --- Wikipedia検索ツール ---
def wiki_search(query: str) -> str:
    try:
        return wikipedia.summary(query, sentences=2, auto_suggest=False)
    except Exception:
        return "Wikipediaで見つかりませんでした"

tools = [
    Tool(
        name="Wikipedia Search",
        func=wiki_search,
        description="Wikipediaでトピックの概要を検索します",
    ),
]

# エージェント初期化
agent = initialize_agent(tools, llm, agent="zero-shot-react-description", verbose=True)

if __name__ == "__main__":
    question = input("質問をどうぞ: ")
    result = agent.run(question)
    print("エージェント:", result)
```