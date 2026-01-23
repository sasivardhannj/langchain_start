from dotenv import load_dotenv
from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama  import ChatOllama

load_dotenv()

def main():
    print("Hello from langchain-start!")

#llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# open weight gemma3 model
llm = ChatOllama(model="gemma3:1b", temperature=0)

prompt_template = PromptTemplate(
    input_variables=["product"],
    template="Suggest some best companies that makes {product}",
)

product = "badminton rackets"

chain = prompt_template | llm

response = chain.invoke({"product": product})
print(response.content)

if __name__ == "__main__":
    main()
