import pandas as pd

df = pd.read_csv("financial_data.csv")

QUERIES = {
    "1": "What is the total revenue?",
    "2": "What is the net income?",
    "3": "How has net income changed over the last year?",
    "4": "How has revenue changed over the last year?",
    "5": "What is the operating cash flow?",
}


def get_change(data, column):
    old = data.iloc[-2][column]
    new = data.iloc[-1][column]
    percent = (new - old) / old * 100
    word = "increased" if new > old else "decreased"
    return f"{word} by USD {abs(new - old):,} million ({abs(percent):.2f}%)"


def simple_chatbot(company, choice):
    data = df[df["Company"].str.lower() == company.lower()].sort_values("Year")
    if data.empty:
        return "Sorry, I only have data for Microsoft, Tesla and Apple."

    name = data.iloc[-1]["Company"]
    year = data.iloc[-1]["Year"]

    if choice == "1":
        return f"{name}'s total revenue in {year} was USD {data.iloc[-1]['Total Revenue']:,} million."
    elif choice == "2":
        return f"{name}'s net income in {year} was USD {data.iloc[-1]['Net Income']:,} million."
    elif choice == "3":
        return f"{name}'s net income {get_change(data, 'Net Income')} in {year}."
    elif choice == "4":
        return f"{name}'s revenue {get_change(data, 'Total Revenue')} in {year}."
    elif choice == "5":
        return f"{name}'s operating cash flow in {year} was USD {data.iloc[-1]['Operating Cash Flow']:,} million."
    else:
        return "Sorry, please choose a number from 1 to 5."


def main():
    print("Financial Chatbot (type 'exit' to stop)")
    while True:
        company = input("\nCompany (Microsoft / Tesla / Apple): ").strip()
        if company.lower() == "exit":
            break
        for number, question in QUERIES.items():
            print(number, "-", question)
        choice = input("Your choice: ").strip()
        if choice.lower() == "exit":
            break
        print(simple_chatbot(company, choice))


if __name__ == "__main__":
    main()
