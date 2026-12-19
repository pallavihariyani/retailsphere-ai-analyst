from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

# Initialize our local LLM
llm = ChatOllama(
    model="qwen2.5:1.5b",
    temperature=0.1,
    num_ctx=2048
)

# Ask a question
response = llm.invoke([
    HumanMessage(
        content="Explain revenue in retail business with an example."
    )
])

print("\nAI Response:")
print(response.content)