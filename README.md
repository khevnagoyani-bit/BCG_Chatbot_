<p align="center"><img src="bot_banner.svg" alt="Financial Chatbot" width="100%"></p>

<p align="center">
<a href="https://www.python.org"><img src="https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white" alt="Python"></a>
<a href="https://pandas.pydata.org"><img src="https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white" alt="pandas"></a>
<a href="https://www.theforage.com"><img src="https://img.shields.io/badge/Forage-BCG%20GenAI-0B7A53" alt="Forage"></a>
</p>

## 📌 Overview

A rule-based chatbot that answers financial questions about **Microsoft, Tesla and Apple**. It was built for Task 2 of the BCG GenAI Job Simulation and uses the data collected in Task 1.

## 🎬 Demo

<img src="bot_demo.svg" alt="Animated chatbot demo" width="100%">

## 🔄 How It Works

```mermaid
flowchart LR
    A[Enter company] --> B[Pick question 1-5] --> C[if-else logic] --> D[Read or calculate from CSV] --> E[Answer]
```

## ❓ Questions It Can Answer

| No. | Question |
|:---:|---|
| 1 | What is the total revenue? |
| 2 | What is the net income? |
| 3 | How has net income changed over the last year? |
| 4 | How has revenue changed over the last year? |
| 5 | What is the operating cash flow? |

## 🚀 How to Run

```bash
git clone https://github.com/khevnagoyani-bit/BCG_Chatbot_.git
cd BCG_Chatbot_
pip install pandas
python chatbot.py
```

Type `exit` to stop.

## 📁 Files

| File | Purpose |
|---|---|
| [chatbot.py](chatbot.py) | Chatbot code |
| [financial_data.csv](financial_data.csv) | Financial data from Task 1 |
| [test_results.txt](test_results.txt) | Sample questions and answers |

## ⚠️ Limitations

- Only three companies and five questions, chosen by number. It does not understand free text.
- Answers use the latest year in the file (2025). Fiscal years end in different months.
- The data is not live. The CSV must be updated by hand.

## 👩‍💻 Author

**Khevna Goyani**

[GitHub](https://github.com/khevnagoyani-bit) • [LinkedIn](https://www.linkedin.com/in/khevnagoyani) • [Email](mailto:khevnagoyani@gmail.com)
