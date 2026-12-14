# from langchain_openai import ChatOpenAI
# from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
# from dotenv import load_dotenv

# load_dotenv()

# model = ChatOpenAI(
#     model="gpt-6-luna",
#     max_completion_tokens=1000
# )

# chat_history = [
#     SystemMessage(content='You are a helpful AI assistant')
# ]

# while True:
#     user_input = input('You: ')
#     chat_history.append(HumanMessage(content=user_input))
#     if user_input == 'exit':
#         break
#     result = model.invoke(chat_history)
#     chat_history.append(AIMessage(content=result.content))
#     print("AI: ",result.content)

# print(chat_history)

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(
    model="gpt-6-luna",
    max_completion_tokens=1000
)

chat_history = [
    SystemMessage(content="You are a helpful AI assistant")
]

while True:
    user_input = input("You: ")

    if user_input.lower().strip() == "exit":
        print("Chat ended!")
        break

    chat_history.append(HumanMessage(content=user_input))

    try:
        result = model.invoke(chat_history)

        chat_history.append(result)

        print("AI:", result.content)

    except Exception as e:
        print("Error:", e)

print(chat_history)

