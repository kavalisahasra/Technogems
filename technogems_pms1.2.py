import streamlit as st
 class FinancialAdvisor:
    def calculate_net_worth(self, assets=0):
    return f"Net Worth: ${(assets - self.debts):.2f}"

    def calculate_ratios(self):
        savings = self.income - self.expenses
        savings_ratio = (savings / self.income) * 100 if self.income else 0
        expense_ratio = (self.expenses / self.income) * 100 if self.income else 0
        return f"Savings Ratio: {savings_ratio:.2f}% | Expense Ratio: {expense_ratio:.2f}%"

    def retirement_readiness(self, savings_balance):
        target = self.expenses * 25
        if savings_balance >= target:
            return " You are financially independent (ready for retirement)."
    return f"Net Worth: ${(assets - self.debts):.2f}"
def calculate_ratios(self):
    savings = self.income - self.expenses
    savings_ratio = (savings / self.income) * 100 if self.income else 0
    expense_ratio = (self.expenses / self.income) * 100 if self.income else 0
    return f"Savings Ratio: {savings_ratio:.2f}% | Expense Ratio: {expense_ratio:.2f}%"
def retirement_readiness(self, savings_balance):
    target = self.expenses * 25
    if savings_balance >= target:
        return " You are financially independent (ready for retirement)."
    else:
        gap = target - savings_balance
        return f"You need ${gap:.2f} more saved for retirement."
def debt_repayment_plan(self, monthly_payment):
    if self.debts == 0:
        return "No debts to repay."
    months = self.debts / monthly_payment if monthly_payment > 0 else float('inf')
    return f"At ${monthly_payment:.2f}/month, you’ll repay debt in ~{months:.1f} months."
# Extra inputs
assets = st.sidebar.number_input("Total Assets ($)", min_value=0, value=50000)
savings_balance = st.sidebar.number_input("Current Savings Balance ($)", min_value=0, value=20000)
monthly_debt_payment = st.sidebar.number_input("Monthly Debt Payment ($)", min_value=0, value=500)

st.subheader(" Extended Recommendations")
st.write(advisor.calculate_net_worth(assets))
st.write(advisor.calculate_ratios())
st.write(advisor.retirement_readiness(savings_balance))
st.write(advisor.debt_repayment_plan(monthly_debt_payment))
