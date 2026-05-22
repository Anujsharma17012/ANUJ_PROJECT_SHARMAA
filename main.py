from agents.langchain_agent import run_agent


while True:

    query = input("\nEnter Query: ")

    if query.lower() == "exit":
        break

    response = run_agent(query)

    print("\nAssistant:\n")
    print(response) 