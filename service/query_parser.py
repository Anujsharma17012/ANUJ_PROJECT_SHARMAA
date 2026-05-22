import re

def extract_filters(user_query):
    filters = {
        "max_price": None,
        "size": None,
        "tags": [],
        "prioritize_sale": False
    }

    query = user_query.lower()

    price_match = re.search(r'under \$?(\d+)', query)
    if price_match:
        filters["max_price"] = float(price_match.group(1))

    size_match = re.search(r'size\s+(\d+)', query)
    if size_match:
        filters["size"] = size_match.group(1)

    if "sale" in query:
        filters["prioritize_sale"] = True

    possible_tags = [
        "modest",
        "evening",
        "formal",
        "fitted",
        "flowy",
        "lace",
        "sleeve",
        "cocktail",
        "casual"
    ]

    for tag in possible_tags:
        if tag in query:
            filters["tags"].append(tag)

    return filters