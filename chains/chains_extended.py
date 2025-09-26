from dotenv import load_dotenv
load_dotenv("../.env")

from langchain_openai import ChatOpenAI
from langchain.schema.output_parser import StrOutputParser
from langchain.prompts import ChatPromptTemplate

from langchain.schema.runnable import RunnableLambda, RunnableSequence

model = ChatOpenAI(model="gpt-4o")

prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a comedian who tells jokes about {topic}"),
        ("user", "Tell me a {joke_count} jokes."),
    ]
)

chain = prompt_template | model | StrOutputParser()

uppercase_output = RunnableLambda(lambda x: x.upper())
word_count = RunnableLambda(lambda x: f"Word count: {len(x.split())}\n\n{x}")

chain = prompt_template | model | StrOutputParser() | uppercase_output | word_count

result = chain.invoke({"topic": "coders", "joke_count": 2})
print(result)
