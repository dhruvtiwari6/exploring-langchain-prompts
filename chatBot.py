from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.1,
)

chat_history = []

while True:
    user_input = input('you : ')
    chat_history.append(user_input)
    if(user_input == 'exit'):
        break
    ai_result = llm.invoke(chat_history)
    chat_history.append(ai_result.content)
    print("AI : " , ai_result.content)



print(chat_history)    