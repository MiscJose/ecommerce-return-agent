from datetime import datetime

from config import MANAGER_PRICE_THRESHOLD
from helper import check_window
from .state import SupportState

def decide(agent_outcome, window, item_price):
   """Return (final_outcome, decided_by), or (None, None) when a manager must decide."""
   if agent_outcome == "resolved":
      return "resolved", "agent"
   if agent_outcome == "deny":
      return "return_denied", "code"
   if agent_outcome == "return":
      if window == "closed":
         return "return_denied", "code"
      if item_price > MANAGER_PRICE_THRESHOLD:
         return None, None
      return "return_approved", "code"
   if agent_outcome == "unsure":
      if window == "closed":
         return "unresolved", "code"
      return None, None
   raise ValueError(f"unknown agent_outcome: {agent_outcome!r}")

def outcome_gate(state: SupportState) -> SupportState:
   # Recompute the window now: it may have closed since load_context ran.
   window = "open" if check_window(state["order_date"], datetime.now()) else "closed"
   final_outcome, decided_by = decide(state["agent_outcome"], window, state["item_price"])
   return {"return_window": window, "final_outcome": final_outcome, "decided_by": decided_by}
