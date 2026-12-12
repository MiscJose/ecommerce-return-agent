from datetime import datetime

from .state import SupportState
from helper import check_window, get_order_item

def load_context(state: SupportState) -> SupportState:
   order_date = state["order_date"]
   now = datetime.now()

   item = get_order_item(state["order_id"])
   return item | {
      "days_elapsed": (now - order_date).days,
      "return_window": "open" if check_window(order_date, now) else "closed",
   }
