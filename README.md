# Financial Chatbot (BCG GenAI Job Simulation, Task 2)

## How to run
1. Install pandas: `pip install pandas`
2. Keep `chatbot.py` and `financial_data.csv` in the same folder.
3. Run: `python chatbot.py`

## How it works
The program reads the data collected in Task 1. The user enters a company name and picks a question number.
if-else conditions choose the answer, and the values are read or calculated from the CSV file.

## Questions it can answer
1. What is the total revenue?
2. What is the net income?
3. How has net income changed over the last year?
4. How has revenue changed over the last year?
5. What is the operating cash flow?

## Limitations
- Only Microsoft, Tesla and Apple.
- Only the five questions above, chosen by number. It does not understand free text.
- Answers use the latest year in the file (2025). Fiscal years end in different months.
- The data is not live. The CSV must be updated by hand.
