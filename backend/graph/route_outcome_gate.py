from .state import SupportState

def route_outcome_gate(state: SupportState) -> str:
   return "manager" if state.get("final_outcome") is None else "finalize"
