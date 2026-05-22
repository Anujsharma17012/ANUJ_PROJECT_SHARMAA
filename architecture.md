# Retail AI Assistant — Architecture Document
1. Project overview :
This project is a simulation-based Retail AI Assistant that handles two roles: Personal Shopper and Customer Support Assistant. The system uses local CSV and text files as the source of truth and a local LLM through Ollama for natural-language responses.

# 2.System architecture
Query enters throught CLI  then the query is passed to agent controller and agents select whether its shopping related or something return stuff.

--> User query
--> Agent controller
--> Tool selection
--> Tool execution
--> Tool result
--> LLM Explanation
--> Final response

## 3. Tools Implemented

The system implements the required tools:

- search_products() — filters products using price, size, tags, stock availability, sale preference, and bestseller score.
- get_product() — retrieves a single product by product ID.
- get_order() — retrieves order information by order ID.
- evaluate_return() — checks return eligibility using order data, product attributes, and policy rules.

## 4. shopping flow
Query parser filters query and fetch useful info about query like size , tags , price etc and passed it to search_products()
also llm explains how this recommendation satify user query 

## 5. Customer support 
For returning or order details they need to fetch order from OrderID  and call evaluate_return()
First fetch order then related product . apply vendor-specific exceptions then
--> checks sale item rules
--> checks normal return window
--> returns a structured decision
 
## 6. Tools selection
he agent first asks the local model to choose the appropriate tool from the available tools. using keyword based security layer because these local models sometime give inconsistant tools response . 
This  approach gives the system agent-like behavior while keeping execution reliable.

## 7. Hallucination Prevention
---> Products and orders information always retreived from CSV files 
---> The LLM is not allowed to invent products, orders, prices, stock, or policies.
---> Invalid order IDs return a refusal message.
---> Invalid product IDs return a refusal message.

## 8. Why this design

I separated the project into tools because each task has a different responsibility
For product recommendations, I need to check real product data such as price, available sizes, stock, sale status etc
For return and exchange requests, I need to follow company policies and vendor-specific rules. This is handled by the return evaluation tool.
I used a local language model mainly to understand user requests and generate human-friendly responses. However, I did not rely on the model to make business decisions because models can sometimes generate incorrect information.
Instead, the actual product filtering, order lookup, and return decisions are handled by Python functions using the provided data files. This makes the system more reliable and reduces incorrect answers.


## 9. Conclusion 
In conclusion , this architecture separates both roles and generate text as response using LLM [Local models] by using data which we fed and follow rules from policy.txt and created mini-agentic system