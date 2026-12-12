from .state import SupportState
from langchain.messages import AIMessage
import os
import psycopg2

DENY_PHRASES = {
   "liquid_damage": "liquid damage",
   "physical_damage": "physical damage",
   "unauthorized_repair": "being opened or repaired outside an authorized service center",
}

def closing_message(final_outcome, decided_by, return_window, deny_category):
   if final_outcome == "resolved":
      return "Glad we could sort that out. Your case is now closed."
   if final_outcome == "return_approved":
      return "Your return has been approved. Please allow 3-5 business days for it to be processed."
   if final_outcome == "return_denied":
      if decided_by == "manager":
         return "Unfortunately your return was not approved after review. Have a good day."
      if deny_category:
         return f"Unfortunately we cannot accept a return, because the product shows signs of {DENY_PHRASES[deny_category]}, which our return policy does not cover."
      return "Unfortunately the return window for this order has closed, so we can no longer accept a return."
   if final_outcome == "unresolved":
      if decided_by == "manager":
         return "We could not resolve this today. Someone from our team will follow up with you."
      return "The return window for this order has closed. We could not settle the problem here, so someone from our team will follow up with you about it."
   raise ValueError(f"unknown final_outcome: {final_outcome!r}")

def finalize_support(state: SupportState) -> SupportState:
   # Build the message first: a bad outcome must fail before anything is written.
   message = closing_message(state["final_outcome"], state["decided_by"], state["return_window"], state["deny_category"])

   conn = psycopg2.connect(os.getenv("DATABASE_URL"))
   try:
      with conn, conn.cursor() as cur:
         cur.execute(
            "insert into support_cases (order_id, item_id, outcome, decided_by, agent_outcome, reason, deny_category, evidence, cited_section_id, cited_heading) "
            "values (%s, %s, %s, %s, %s, %s, %s, %s, %s, (select heading from manual_sections where section_id = %s))",
            (state["order_id"], state["item_id"], state["final_outcome"], state["decided_by"], state["agent_outcome"], state.get("reason"),
             state["deny_category"], state["evidence"], state["cited_section_id"], state["cited_section_id"]),
         )
   finally:
      conn.close()

   return {"messages": [AIMessage(message, additional_kwargs={"channel": "customer"})]}
