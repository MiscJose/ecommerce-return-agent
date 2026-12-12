from .state import ReturnState

def route_order_finder(state: ReturnState) -> str:
   return "found" if state.get("order_id") is not None else "not_found"
