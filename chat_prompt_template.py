from langchain_core.messages import SystemMessage, HumanMessage,AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.1,
)

chat_template = ChatPromptTemplate([
    ('system' , 'you are a helpful {domain} expert'),
    ('human' , 'explain in simple terms , what is {topic}')
])

prompt = chat_template.invoke({'domain'  : 'cricket' , 'topic':'Dusra'})
print(prompt)