from tools.product_tools import search_products
from service.llm import llm
from service.query_parser import extract_filters

def shopping_assistant(user_query):

    filters = extract_filters(user_query)
    results = search_products(
        max_price=filters["max_price"],
        size=filters["size"],
        tags=filters["tags"],
        prioritize_sale=filters["prioritize_sale"]
    )
    if not results:

        return "No matching products found."
    
    product_context = ""

    for product in results:

        product_context += f"""
        Product: {product['title']}
        Vendor: {product['vendor']}
        Price: {product['price']}
        Sale: {product['is_sale']}
        Bestseller Score: {product['bestseller_score']}
        Tags: {product['tags']}
        """

    prompt = f"""
    You are a helpful retail shopping assistant.

    Customer Query:
    {user_query}

    Matching Products:
    {product_context}

    Explain which products best fit the customer needs.
    Mention:
    - price
    - sale status
    - stock suitability
    - bestseller quality

    Do not invent products.
    """


    response = llm.invoke(prompt) 

    return response

