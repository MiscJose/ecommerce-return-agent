from .state import ReturnState

def route_outcome_gate(state: ReturnState) -> str:
   return "manager" if state.get("final_outcome") is None else "finalize"
