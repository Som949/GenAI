# from langchain_openai import OpenAI
# from dotenv import load_dotenv

# load_dotenv()  # Load environment variables from .env file


# llm = OpenAI(model='gpt-6-luna')

# result = llm.invoke("What is the capital of India")

# print(result.content)


from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

result = llm.invoke("What is the capital of India?")

print(result.content)


