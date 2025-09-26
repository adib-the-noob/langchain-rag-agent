from dotenv import load_dotenv
load_dotenv("../.env")

from langchain_openai import ChatOpenAI
from langchain.schema.output_parser import StrOutputParser
from langchain.prompts import ChatPromptTemplate

model = ChatOpenAI(model="gpt-4o")

prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a comedian who tells jokes about {topic}"),
        ("user", "Tell me a {joke_count} jokes."),
    ]
)


chain = prompt_template | model | StrOutputParser()

result = chain.invoke({"topic": "coders", "joke_count": 2})
print(result)

