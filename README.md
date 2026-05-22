# Retail AI Assistant

## Overview

Retail AI Assistant is a simulation-based agentic AI system that performs two retail-focused roles:

- Personal Shopper (Product Recommendation Assistant)
- Customer Support Assistant (Returns and Exchange Support)

The project uses local CSV files as the source of truth and a local LLM running through Ollama for generating human-friendly responses.

---

## Features

### Personal Shopper

- Recommends products based on user preferences
- Filters products using:
  - Price
  - Size availability
  - Stock availability
  - Product tags
  - Sale preference
  - Bestseller score
- Explains why recommended products match user requirements

### Customer Support

- Retrieves order information
- Retrieves product information
- Evaluates return eligibility
- Applies return and exchange policies
- Handles vendor-specific exceptions
- Prevents invalid order lookups

---

## Project Structure

```text
Retail_ai_assistant/
│
├── agents/
│   ├── retail_agent.py
│   └── langchain_agent.py
│   └── main_agent.py
│
├── tools/
│   ├── product_tools.py
│   ├── order_tools.py
│   └── return_tools.py
│
├── service/
│   ├── llm.py
│   └── query_parser.py
│   └── rag.py
│
├── data/
│   ├── product_inventory.csv
│   ├── orders.csv
│   └── policies.txt
│
├── architecture.md
├── requirements.txt
├── main.py
└── README.md
```

---

## Setup Instructions

### 1. Clone Repository

```bash
git clone <repository-url>
```

Move into project directory:

```bash
cd Retail_ai_assistant
```

---

### 2. Create Virtual Environment

Windows:

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Install Ollama

Download Ollama:

https://ollama.com

Pull the Phi-3 model:

```bash
ollama pull phi3
```

Verify installation:

```bash
ollama run phi3
```

---

### 5. Verify Data Files

Ensure the following files are present inside the `data` folder:

```text
product_inventory.csv
orders.csv
policies.txt
```

---

### 6. Run the Application

```bash
python main.py
```

---

## Example Queries

### Shopping Queries

```text
I need a modest evening gown under $300 in size 8. I prefer something on sale.
```

```text
Show me a fitted formal dress under $450 in size 10.
```

### Customer Support Queries

```text
Can I return order O0001?
```

```text
Order O0002 doesn't fit. Can I exchange it?
```

### Edge Case

```text
Can I return order O9999?
```

Expected Output:

```text
Order ID not found.
```

---

## How the System Works

```text
User Query
     ↓
Agent Controller
     ↓
Tool Selection
     ↓
Tool Execution
     ↓
Tool Result
     ↓
LLM Explanation
     ↓
Final Response
```

The system uses structured tools to retrieve information and apply business rules. The local language model is only responsible for generating user-friendly explanations.

---

## Tools Used

### search_products()

Filters products based on:

- Price
- Size
- Stock availability
- Tags
- Sale preference
- Bestseller score

### get_product()

Retrieves a product using Product ID.

### get_order()

Retrieves order information using Order ID.

### evaluate_return()

Evaluates return eligibility based on:

- Order date
- Product attributes
- Vendor-specific rules
- Sale item rules
- Clearance item rules
- Return policies

---

## Hallucination Prevention

To improve reliability:

- Product data is retrieved from CSV files
- Order data is retrieved from CSV files
- Return decisions are rule-based
- Invalid order IDs are rejected
- Invalid product IDs are rejected
- The model is not allowed to invent product or order information

---

## Demo Video

Video Explanation:

[https://go.screenpal.com/watch/cOh3lOntmTu]
