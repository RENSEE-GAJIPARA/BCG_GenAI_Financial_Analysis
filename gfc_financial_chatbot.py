"""
BCG X GenAI Consulting — Task 2
AI-Powered Financial Chatbot Prototype
Client: Global Finance Corp. (GFC)
Author: Rensee | Date: February 25, 2026
"""

import pandas as pd
import re

# ─────────────────────────────────────────────────────────────────────────────
# SECTION 1: Financial Dataset (from Task 1 analysis)
# ─────────────────────────────────────────────────────────────────────────────

data = {
    'Company':      ['Microsoft']*3 + ['Tesla']*3 + ['Apple']*3,
    'Fiscal Year':  [2021, 2022, 2023] * 3,
    'Total Revenue (B)':             [168.09, 198.27, 211.92, 53.82,  81.46,  96.77,  365.82, 394.33, 383.29],
    'Net Income (B)':                [61.27,  72.74,  72.36,  5.52,   12.56,  14.99,  94.68,  99.80,  96.99],
    'Total Assets (B)':              [333.78, 364.84, 411.98, 62.13,  82.34,  106.62, 351.00, 352.76, 352.58],
    'Total Liabilities (B)':         [191.79, 198.30, 205.75, 30.55,  36.44,  43.11,  287.91, 302.08, 290.44],
    'Cash Flow from Operations (B)': [76.74,  89.03,  87.58,  11.50,  14.48,  13.26,  104.04, 122.15, 110.54],
}

df = pd.DataFrame(data)
df['Net Profit Margin (%)']    = (df['Net Income (B)'] / df['Total Revenue (B)'] * 100).round(2)
df['Shareholders Equity (B)']  = (df['Total Assets (B)'] - df['Total Liabilities (B)']).round(2)
df['Debt-to-Equity Ratio']     = (df['Total Liabilities (B)'] / df['Shareholders Equity (B)']).round(2)
df['Revenue Growth (%)']       = df.groupby('Company')['Total Revenue (B)'].pct_change().mul(100).round(2)
df['Net Income Growth (%)']    = df.groupby('Company')['Net Income (B)'].pct_change().mul(100).round(2)


# ─────────────────────────────────────────────────────────────────────────────
# SECTION 2: Helper Functions
# ─────────────────────────────────────────────────────────────────────────────

def get_row(company, year):
    return df[(df['Company'] == company) & (df['Fiscal Year'] == year)].iloc[0]

def get_latest(company):
    return df[df['Company'] == company].sort_values('Fiscal Year').iloc[-1]

def pct_change(old, new):
    return ((new - old) / old * 100)


# ─────────────────────────────────────────────────────────────────────────────
# SECTION 3: Build Predefined Response Database
# ─────────────────────────────────────────────────────────────────────────────

def build_responses():
    responses = {}
    companies = ['Microsoft', 'Tesla', 'Apple']

    for c in companies:
        r21 = get_row(c, 2021)
        r22 = get_row(c, 2022)
        r23 = get_row(c, 2023)
        rev_growth = pct_change(r21['Total Revenue (B)'], r23['Total Revenue (B)'])
        ni_growth  = pct_change(r21['Net Income (B)'],    r23['Net Income (B)'])
        avg_margin = df[df['Company'] == c]['Net Profit Margin (%)'].mean()

        responses[c] = {
            'total_revenue': (
                f"📊 {c} Total Revenue (FY2021–2023):\n"
                f"   FY2021: ${r21['Total Revenue (B)']:.2f}B\n"
                f"   FY2022: ${r22['Total Revenue (B)']:.2f}B\n"
                f"   FY2023: ${r23['Total Revenue (B)']:.2f}B\n"
                f"   ➜ Revenue {'grew' if rev_growth > 0 else 'declined'} by {abs(rev_growth):.1f}% "
                f"from FY2021 to FY2023."
            ),
            'net_income': (
                f"💰 {c} Net Income (FY2021–2023):\n"
                f"   FY2021: ${r21['Net Income (B)']:.2f}B\n"
                f"   FY2022: ${r22['Net Income (B)']:.2f}B\n"
                f"   FY2023: ${r23['Net Income (B)']:.2f}B\n"
                f"   ➜ Net income {'increased' if ni_growth > 0 else 'decreased'} "
                f"by {abs(ni_growth):.1f}% over this period."
            ),
            'profit_margin': (
                f"📈 {c} Net Profit Margin (FY2021–2023):\n"
                f"   FY2021: {r21['Net Profit Margin (%)']:.1f}%\n"
                f"   FY2022: {r22['Net Profit Margin (%)']:.1f}%\n"
                f"   FY2023: {r23['Net Profit Margin (%)']:.1f}%\n"
                f"   ➜ 3-Year Average Margin: {avg_margin:.1f}%"
            ),
            'total_assets': (
                f"🏦 {c} Total Assets (FY2021–2023):\n"
                f"   FY2021: ${r21['Total Assets (B)']:.2f}B\n"
                f"   FY2022: ${r22['Total Assets (B)']:.2f}B\n"
                f"   FY2023: ${r23['Total Assets (B)']:.2f}B\n"
                f"   ➜ Asset base {'expanded' if r23['Total Assets (B)'] > r21['Total Assets (B)'] else 'contracted'} "
                f"by {abs(pct_change(r21['Total Assets (B)'], r23['Total Assets (B)'])):.1f}% over 3 years."
            ),
            'cash_flow': (
                f"💵 {c} Cash Flow from Operations (FY2021–2023):\n"
                f"   FY2021: ${r21['Cash Flow from Operations (B)']:.2f}B\n"
                f"   FY2022: ${r22['Cash Flow from Operations (B)']:.2f}B\n"
                f"   FY2023: ${r23['Cash Flow from Operations (B)']:.2f}B\n"
                f"   ➜ Strong operating cash flow indicates robust core business performance."
            ),
            'debt_equity': (
                f"⚖️  {c} Debt-to-Equity Ratio (FY2021–2023):\n"
                f"   FY2021: {r21['Debt-to-Equity Ratio']:.2f}x\n"
                f"   FY2022: {r22['Debt-to-Equity Ratio']:.2f}x\n"
                f"   FY2023: {r23['Debt-to-Equity Ratio']:.2f}x\n"
                f"   ➜ {'High leverage — significant use of debt financing.' if r23['Debt-to-Equity Ratio'] > 2 else 'Moderate leverage — balanced capital structure.'}"
            ),
            'financial_health': (
                f"🔍 {c} Financial Health Summary (FY2023):\n"
                f"   Revenue:            ${r23['Total Revenue (B)']:.2f}B\n"
                f"   Net Income:         ${r23['Net Income (B)']:.2f}B\n"
                f"   Profit Margin:      {r23['Net Profit Margin (%)']:.1f}%\n"
                f"   Total Assets:       ${r23['Total Assets (B)']:.2f}B\n"
                f"   Operating Cash Flow:${r23['Cash Flow from Operations (B)']:.2f}B\n"
                f"   Debt-to-Equity:     {r23['Debt-to-Equity Ratio']:.2f}x\n"
                f"   ➜ Overall: {c} shows {'strong' if r23['Net Profit Margin (%)'] > 20 else 'solid'} "
                f"financial health with {'excellent' if avg_margin > 25 else 'healthy'} profitability."
            ),
            'revenue_growth': (
                f"📉📈 {c} Year-over-Year Revenue Growth:\n"
                f"   FY2021→FY2022: {'+' if r22['Revenue Growth (%)'] > 0 else ''}"
                f"{r22['Revenue Growth (%)'] if not pd.isna(r22['Revenue Growth (%)']) else 'N/A'}%\n"
                f"   FY2022→FY2023: {'+' if r23['Revenue Growth (%)'] > 0 else ''}"
                f"{r23['Revenue Growth (%)'] if not pd.isna(r23['Revenue Growth (%)']) else 'N/A'}%\n"
                f"   ➜ Cumulative FY2021→FY2023: {'+' if rev_growth > 0 else ''}{rev_growth:.1f}%"
            ),
        }
    return responses

RESPONSES = build_responses()


# ─────────────────────────────────────────────────────────────────────────────
# SECTION 4: GFC Financial Chatbot Class
# ─────────────────────────────────────────────────────────────────────────────

class GFCFinancialChatbot:
    """
    Rule-based AI financial chatbot for Global Finance Corp.
    Responds to predefined queries about Microsoft, Tesla, and Apple financials.
    """

    COMPANY_ALIASES = {
        'microsoft': 'Microsoft', 'msft': 'Microsoft',
        'tesla':     'Tesla',     'tsla': 'Tesla',
        'apple':     'Apple',     'aapl': 'Apple',
    }

    QUERY_KEYWORDS = {
        'revenue_growth':   ['revenue growth', 'revenue change', 'revenue trend', 'growing revenue'],
        'total_revenue':    ['revenue', 'sales', 'turnover'],
        'net_income':       ['net income', 'profit', 'earnings', 'net profit', 'bottom line'],
        'profit_margin':    ['margin', 'profit margin', 'profitability', 'margins'],
        'total_assets':     ['assets', 'total assets', 'asset base'],
        'cash_flow':        ['cash flow', 'operating cash', 'cash from operations', 'liquidity'],
        'debt_equity':      ['debt', 'debt-to-equity', 'd/e', 'leverage', 'liabilities'],
        'financial_health': ['health', 'summary', 'overview', 'performance', 'overall', 'how is', 'doing'],
    }

    HELP_MSG = (
        "\n📌 GFC Financial Chatbot — Available Queries:\n"
        "─" * 50 + "\n"
        "Companies: Microsoft (MSFT) | Tesla (TSLA) | Apple (AAPL)\n"
        "Period:    FY2021, FY2022, FY2023\n\n"
        "Example queries:\n"
        "  • 'What is Apple's total revenue?'\n"
        "  • 'How has Tesla's net income changed?'\n"
        "  • 'What is Microsoft's profit margin?'\n"
        "  • 'Tell me about Apple's cash flow'\n"
        "  • 'What is Tesla's debt-to-equity ratio?'\n"
        "  • 'Give me a financial health summary for Microsoft'\n"
        "  • 'What is Apple's revenue growth?'\n"
        "  • Type 'compare' to see all companies side by side\n"
        "  • Type 'quit' to exit\n"
        "─" * 50
    )

    def __init__(self):
        self.conversation_history = []
        self.last_company = None
        self.query_count  = 0

    def detect_company(self, text):
        text_lower = text.lower()
        for alias, company in self.COMPANY_ALIASES.items():
            if alias in text_lower:
                return company
        return self.last_company  # state management fallback

    def detect_query_type(self, text):
        text_lower = text.lower()
        # Match longer keywords first (more specific)
        for query_type, keywords in sorted(
            self.QUERY_KEYWORDS.items(),
            key=lambda x: max(len(k) for k in x[1]), reverse=True
        ):
            for kw in keywords:
                if kw in text_lower:
                    return query_type
        return None

    def respond(self, user_input):
        user_input = user_input.strip()
        self.conversation_history.append({'role': 'user', 'content': user_input})
        self.query_count += 1

        lower = user_input.lower()

        # Special commands
        if lower in ['quit', 'exit', 'bye', 'goodbye']:
            response = (
                f"\n✅ Session complete! You asked {self.query_count} question(s).\n"
                f"Thank you for using the GFC Financial Chatbot. Goodbye!\n"
            )
        elif lower in ['help', '?', 'what can you do', 'commands']:
            response = self.HELP_MSG
        elif lower in ['compare', 'comparison', 'all companies', 'all']:
            response = self._compare_all()
        else:
            company    = self.detect_company(user_input)
            query_type = self.detect_query_type(user_input)

            if company:
                self.last_company = company

            if not company and not self.last_company:
                response = (
                    "⚠️  Please specify a company: Microsoft, Tesla, or Apple.\n"
                    "Example: 'What is Tesla's revenue?' | Type 'help' for all options."
                )
            elif not company and self.last_company:
                company = self.last_company
                if not query_type:
                    response = (
                        f"ℹ️  Continuing with {company}. What metric would you like to know?\n"
                        "Type 'help' to see all available queries."
                    )
                else:
                    response = f"[Continuing with {company}]\n" + RESPONSES[company][query_type]
            elif not query_type:
                response = (
                    f"ℹ️  I found '{company}' but couldn't identify the metric.\n"
                    f"Type 'help' to see what I can answer about {company}."
                )
            else:
                response = RESPONSES[company][query_type]

        self.conversation_history.append({'role': 'bot', 'content': response})
        return response

    def _compare_all(self):
        companies = ['Microsoft', 'Tesla', 'Apple']
        latest = {c: get_latest(c) for c in companies}
        lines = ["\n📊 FY2023 Cross-Company Comparison\n" + "─" * 50]
        metrics = [
            ('Total Revenue (B)',              'Total Revenue ($B)',      '$', 'B'),
            ('Net Income (B)',                 'Net Income ($B)',         '$', 'B'),
            ('Net Profit Margin (%)',          'Profit Margin',           '',  '%'),
            ('Cash Flow from Operations (B)', 'Operating Cash Flow ($B)', '$', 'B'),
            ('Debt-to-Equity Ratio',          'Debt-to-Equity',          '',  'x'),
        ]
        for col, label, prefix, suffix in metrics:
            vals = {c: latest[c][col] for c in companies}
            # For D/E, lower is generally better
            leader = min(vals, key=vals.get) if 'Equity' in col else max(vals, key=vals.get)
            lines.append(f"\n  {label}:")
            for c in companies:
                v = vals[c]
                star = " ⭐" if c == leader else ""
                lines.append(f"    {c:<12}: {prefix}{v:>7.2f}{suffix}{star}")
        lines.append("\n" + "─" * 50)
        lines.append("  ⭐ = leader in that category")
        return "\n".join(lines)

    def run_interactive(self):
        """Launch interactive command-line session."""
        print("\n" + "=" * 60)
        print("  🤖 GFC Financial Chatbot — BCG X GenAI Consulting")
        print("=" * 60)
        print("  Client: Global Finance Corp. (GFC)")
        print("  Data:   Microsoft | Tesla | Apple (FY2021–2023)")
        print("=" * 60)
        print("  Type 'help' for available queries | 'quit' to exit\n")

        while True:
            try:
                user_input = input("You: ").strip()
                if not user_input:
                    continue
                response = self.respond(user_input)
                print(f"\nBot: {response}\n")
                if user_input.lower() in ['quit', 'exit', 'bye', 'goodbye']:
                    break
            except (KeyboardInterrupt, EOFError):
                print("\n\nSession interrupted. Goodbye!")
                break


# ─────────────────────────────────────────────────────────────────────────────
# SECTION 5: Run predefined test queries (demonstration mode)
# ─────────────────────────────────────────────────────────────────────────────

def run_demo():
    """Run a set of predefined test queries to demonstrate chatbot functionality."""
    bot = GFCFinancialChatbot()

    test_queries = [
        "help",
        "What is Apple's total revenue?",
        "How has Tesla's net income changed over the last year?",
        "Tell me about Microsoft's profit margin",
        "What is Apple's cash flow from operations?",
        "Give me Tesla's debt-to-equity ratio",
        "Give me a financial health summary for Microsoft",
        "What is Apple's revenue growth?",
        "compare",
        # Error handling tests
        "What are the margins?",          # no company → uses last (Apple from state)
        "Tell me about XYZ Corp",         # unknown company
        "How is Google doing?",           # unknown company
    ]

    print("\n" + "=" * 65)
    print("  🧪 CHATBOT DEMO — Predefined Test Queries")
    print("=" * 65)

    for i, query in enumerate(test_queries, 1):
        print(f"\n[Query {i:02d}] You: {query}")
        response = bot.respond(query)
        print(f"          Bot: {response}")
        print("          " + "-" * 55)

    print(f"\n✅ Demo complete. {bot.query_count} queries processed.")
    print(f"   Conversation history entries: {len(bot.conversation_history)}")
    return bot


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        chatbot = GFCFinancialChatbot()
        chatbot.run_interactive()
    else:
        demo_bot = run_demo()
