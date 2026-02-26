# GFC Financial Chatbot — Brief Documentation
## BCG X GenAI Consulting | Task 2 | February 25, 2026

---

## Overview
A rule-based AI-powered financial chatbot prototype for **Global Finance Corp. (GFC)**,
developed as part of the BCG X GenAI Consulting simulation.

**Author:** Rensee (Junior Data Scientist)
**Manager:** Aisha, Senior Data Scientist, BCG GenAI Team
**Client:** Global Finance Corp. (GFC)

---

## Files in This Package

| File | Description |
|------|-------------|
| `gfc_financial_chatbot.py` | Main Python chatbot script (runnable) |
| `BCG_GenAI_Task2_Chatbot.ipynb` | Jupyter Notebook with full walkthrough |
| `BCG_GenAI_Task2_Chatbot.pdf` | PDF export of the notebook |
| `README.md` | This documentation file |

---

## How to Run

### Option 1: Demo mode (predefined test queries)
```bash
python gfc_financial_chatbot.py
```

### Option 2: Interactive mode (type your own questions)
```bash
python gfc_financial_chatbot.py --interactive
```

### Option 3: Jupyter Notebook
```bash
jupyter notebook BCG_GenAI_Task2_Chatbot.ipynb
```

---

## Supported Companies & Period
- **Microsoft** (MSFT)
- **Tesla** (TSLA)
- **Apple** (AAPL)
- **Period:** FY2021, FY2022, FY2023

---

## Available Query Types

| Query Type | Keywords |
|---|---|
| Total Revenue | revenue, sales, turnover |
| Net Income | net income, profit, earnings |
| Profit Margin | margin, profitability |
| Total Assets | assets, total assets |
| Cash Flow | cash flow, operating cash, liquidity |
| Debt-to-Equity | debt, leverage, d/e |
| Financial Health | health, summary, overview, performance |
| Revenue Growth | revenue growth, revenue trend |
| Cross-Company Comparison | compare, all companies |

---

## Example Queries
```
"What is Apple's total revenue?"
"How has Tesla's net income changed?"
"Tell me about Microsoft's profit margin"
"What is Apple's cash flow from operations?"
"Give me Tesla's debt-to-equity ratio"
"Financial health summary for Microsoft"
"What is Apple's revenue growth?"
"compare"
```

---

## Design Principles
- **Rule-based logic**: If-else keyword matching → predefined data responses
- **State management**: Remembers last referenced company across turns
- **Error handling**: Graceful fallback messages with helpful guidance
- **Simplification**: Plain-language financial explanations (no jargon)
- **Data structuring**: Pandas DataFrame → JSON-like response map

---

## Limitations
- Only 3 companies, 3 fiscal years (static dataset)
- Predefined queries only — not a general-purpose NLP system
- Keyword matching is phrasing-sensitive
- No persistent session storage

## Next Steps for Production
- NLP integration (spaCy / LLM API) for semantic understanding
- Live SEC EDGAR API connection for real-time data
- Flask/FastAPI web deployment
- ML-based query expansion beyond predefined types

---
*BCG X GenAI Consulting Team | Global Finance Corp. Project*
