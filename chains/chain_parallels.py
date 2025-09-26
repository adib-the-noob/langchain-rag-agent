from dotenv import load_dotenv
load_dotenv("../.env")

from langchain_core.runnables import chain
from langchain_openai import ChatOpenAI
from langchain.schema.output_parser import StrOutputParser
from langchain.prompts import ChatPromptTemplate

from langchain.schema.runnable import RunnableLambda, RunnableParallel

model = ChatOpenAI(model="gpt-4o")

prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", "You are an expert product reviewer."),
        ("human", "List the Main Features of the product {product_name}."),
    ]
)

def analyze_pros(features):
    pros_templates = ChatPromptTemplate.from_messages(
        [
            ("system", "You are an expert product reviewer."),
            (
                "human",
                "Given the following features, list the Pros:\n{features}",
            ),
        ]
    )
    result = (pros_templates | model | StrOutputParser()).invoke({"features": features})
    print("=="*20)
    print("Pros:", result)   
    print("=="*20)
    return result

def analyze_cons(features):
    cons_templates = ChatPromptTemplate.from_messages(
        [
            ("system", "You are an expert product reviewer."),
            (
                "human",
                "Given the following features, list the Cons:\n{features}",
            ),
        ]
    )
    result =  (cons_templates | model | StrOutputParser()).invoke({"features": features})
    print("=="*20)
    print("Cons:", result)
    print("=="*20)
    return result

def combine_pros_cons(x):
    result = f"Pros:\n{x['pros']}\n\nCons:\n{x['cons']}"
    print("=="*20)
    print("Combined Result:", result)
    print("=="*20)
    return result

pros_branch = RunnableLambda(lambda x: analyze_pros(x))
cons_branch = RunnableLambda(lambda x: analyze_cons(x))

chain = (
    prompt_template
    | model
    | StrOutputParser()
    | RunnableParallel(pros=pros_branch, cons=cons_branch)
    | RunnableLambda(combine_pros_cons)
)

result = chain.invoke({"product_name": "iPhone 15"})
print(result)
