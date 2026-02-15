from langchain_openai import ChatOpenAI
from knowledge import get_knowledge
from dotenv import load_dotenv
from langchain.messages import HumanMessage, SystemMessage

load_dotenv()

client = ChatOpenAI()

def get_ai_response(user_message:str):
    knowledge = get_knowledge(user_message)
    
    system_prompt = """
    You are a customer support assistant.
    Be polite, clear, and helpful.
    """
    if knowledge:
        user_message = f"""
        Use this information to answer: {knowledge}
        Question: {user_message}
        """
    response = client.invoke([SystemMessage(content=system_prompt),HumanMessage(content=user_message)
    ])
    
    return response.content