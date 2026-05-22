from agents.retail_agent import shopping_assistant
from tools.return_tools import evaluate_return

def retail_agent(user_query):

    query_lower = user_query.lower()

    if "return" in query_lower or "exchange" in query_lower:

        
        words = user_query.split()

        order_id = None

        for word in words:
            if word.startswith("O"):
                order_id = word
                break


        if not order_id:

            return "Please provide a valid order ID."
        result = evaluate_return(order_id)

        return result
    else:

        return shopping_assistant(user_query)