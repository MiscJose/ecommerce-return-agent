from .state import SupportState
from langgraph.types import interrupt
from langchain.messages import HumanMessage, AIMessage

from helper import find_order

def order_finder(state: SupportState) -> SupportState:

   additional_kwargs = {"channel": "customer"}
   ai_msg = "What is your order id?"
   human_msg = interrupt({"question": ai_msg, "additional_kwargs": additional_kwargs})
   human_msg_clean = human_msg.strip()
   order = find_order(human_msg_clean) if human_msg_clean.isdigit() else None

   messages = [AIMessage(ai_msg, additional_kwargs=additional_kwargs), HumanMessage(human_msg, additional_kwargs=additional_kwargs)]

   return (order or {}) | {"messages": messages}