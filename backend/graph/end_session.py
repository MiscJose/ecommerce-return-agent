from .state import ReturnState
from langchain.messages import AIMessage

def end_session(state: ReturnState) -> ReturnState:
   ai_msg = AIMessage("We could not find an order with that id, so this session is closing. Please check the number and start again.", additional_kwargs={"channel": "customer"})
   return {"messages": [ai_msg]}
