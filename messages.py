from langchain_core.messages import SystemMessage, HumanMessage,AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.1,
)

messages = [
    SystemMessage(content="you are a helpful assistant"),
]


while True:
    user_input = input('you : ')
    messages.append(HumanMessage(user_input))
    if(user_input == 'exit'):
        break
    ai_result = llm.invoke(messages)
    messages.append(AIMessage(content=ai_result.content))
    print("AI : " , ai_result.content)



print(messages)   

result = llm.invoke(messages)
messages.append(AIMessage(content=result.content))

print(messages)