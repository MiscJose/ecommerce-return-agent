from datetime import datetime
from decimal import Decimal

from typing import TypedDict, Annotated, Literal
from langchain.messages import AnyMessage
from langgraph.graph.message import add_messages

ReturnWindow = Literal["open", "closed"]
AgentOutcome = Literal["resolved", "return", "deny", "unsure"]
FinalOutcome = Literal["resolved", "return_approved", "return_denied", "unresolved"]
DecidedBy = Literal["agent", "code", "manager"]
DenyCategory = Literal["liquid_damage", "physical_damage", "unauthorized_repair"]


class SupportState(TypedDict):
   # Set by order_finder and load_context (code)
   order_id: int | None
   order_date: datetime | None
   item_id: int | None
   product_id: int | None
   product_name: str | None
   item_price: Decimal | None
   days_elapsed: int | None
   return_window: ReturnWindow | None

   # One shared conversation list. The API returns only customer and manager messages.
   messages: Annotated[list[AnyMessage], add_messages]

   # The customer's first answer to the agent, in their own words. Stored as support_cases.reason.
   reason: str | None

   # Agent loop: one step is one model call
   step_count: int

   # What the agent proposed (the recommendation). For unsure, the cause goes in evidence.
   agent_outcome: AgentOutcome | None
   evidence: str | None
   cited_section_id: int | None
   deny_category: DenyCategory | None

   # What was decided. Set only by outcome_gate or manager_review.
   final_outcome: FinalOutcome | None
   decided_by: DecidedBy | None

default_support_state = {
   "order_id": None,
   "order_date": None,
   "item_id": None,
   "product_id": None,
   "product_name": None,
   "item_price": None,
   "days_elapsed": None,
   "return_window": None,
   "messages": [],
   "reason": None,
   "step_count": 0,
   "agent_outcome": None,
   "evidence": None,
   "cited_section_id": None,
   "deny_category": None,
   "final_outcome": None,
   "decided_by": None,
}
