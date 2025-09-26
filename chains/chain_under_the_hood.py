from dotenv import load_dotenv
load_dotenv("../.env")

from langchain_openai import ChatOpenAI
# from langchain.schema.output_parser import StrOutputParser
from langchain.prompts import ChatPromptTemplate

from langchain.schema.runnable import RunnableLambda, RunnableSequence

model = ChatOpenAI(model="gpt-4o")

prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a comedian who tells jokes about {topic}"),
        ("user", "Tell me a {joke_count} jokes."),
    ]
)


# chain = prompt_template | model | StrOutputParser()

format_propmt = RunnableLambda(lambda x: prompt_template.format_messages(**x))
invoke_model = RunnableLambda(lambda x: model.invoke(x))
parse_response = RunnableLambda(lambda x: x.content) 

chain = RunnableSequence(first=format_propmt, middle=[invoke_model], last=parse_response)

result = chain.invoke({"topic": "coders", "joke_count": 2})
print(result)

