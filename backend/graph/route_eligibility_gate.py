from .state import SupportState

def route_eligibility_gate(state: SupportState) -> str:

   return_reason = state.get('return_reason')

   if return_reason is not None:
      return "eligible"
   else:
      return "ineligible"