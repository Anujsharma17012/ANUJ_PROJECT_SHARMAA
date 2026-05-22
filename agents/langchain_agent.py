import re
from service.llm import llm
from service.query_parser import extract_filters
from tools.product_tools import search_products, get_product
from tools.order_tools import get_order
from tools.return_tools import evaluate_return


def extract_order_id(query):
    match = re.search(r"O\d+", query.upper())
    return match.group(0) if match else None


def run_agent(user_query):
    query = user_query.lower()

    
    decision_prompt = f"""
You are a retail AI agent. Choose exactly one tool for this user query.

Available tools:
1. search_products - for product recommendations or shopping help
2. get_product - for details about a specific product ID
3. get_order - for checking order details
4. evaluate_return - for return, refund, or exchange questions

User query:
{user_query}

Reply with only the tool name.
"""

    tool_choice = llm.invoke(decision_prompt).strip().lower()


    if "return" in query or "refund" in query or "exchange" in query:
        tool_choice = "evaluate_return"
    elif "order" in query and "return" not in query:
        tool_choice = "get_order"
    elif "product" in query and re.search(r"P\d+", user_query.upper()):
        tool_choice = "get_product"
    else:
        tool_choice = "search_products"

    if tool_choice == "evaluate_return":
        order_id = extract_order_id(user_query)

        if not order_id:
            return "Please provide a valid order ID."

        result = evaluate_return(order_id)
        return explain_response(user_query, result)

    if tool_choice == "get_order":
        order_id = extract_order_id(user_query)

        if not order_id:
            return "Please provide a valid order ID."

        result = get_order(order_id)

        if not result:
            return "Order ID not found."

        return explain_response(user_query, result)

    if tool_choice == "get_product":
        product_id_match = re.search(r"P\d+", user_query.upper())

        if not product_id_match:
            return "Please provide a valid product ID."

        product_id = product_id_match.group(0)
        result = get_product(product_id)

        if not result:
            return "Product does not exist."

        return explain_response(user_query, result)

    filters = extract_filters(user_query)

    results = search_products(
        max_price=filters["max_price"],
        size=filters["size"],
        tags=filters["tags"],
        prioritize_sale=filters["prioritize_sale"]
    )

    if not results:
        return "No matching products found."

    return explain_response(user_query, results)


def explain_response(user_query, tool_result):
    prompt = f"""
You are a retail AI assistant.

User query:
{user_query}

Tool result:
{tool_result}

Use only the tool result above. Do not invent products, orders, prices, policies, or stock.
Explain the answer clearly and briefly.
"""

    return llm.invoke(prompt)   