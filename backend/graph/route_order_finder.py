from .state import SupportState

def route_order_finder(state: SupportState) -> str:
   return "found" if state.get("order_id") is not None else "not_found"
