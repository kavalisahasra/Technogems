import streamlit as st

class FinancialAdvisor:
    def __init__(self, income, expenses, age, risk_tolerance, debts=0, goals=None):
        self.income = income
        self.expenses = expenses
        self.age = age
        self.risk_tolerance = risk_tolerance
        self.debts = debts
        self.goals = goals if goals else {}

    def suggest_savings(self):
        discretionary = self.income - self.expenses
        savings_rate = 0.2 if self.age < 35 else 0.15
        suggested_savings = min(discretionary, self.income * savings_rate)
        return f"Suggested monthly savings: ${suggested_savings:.2f}"

    def suggest_taxes(self):
        income = self.income
        tax = 0
        if income > 100000:
            tax += (income - 100000) * 0.3
            income = 100000
        if income > 40000:
            tax += (income - 40000) * 0.2
            income = 40000
        tax += income * 0.1
        return f"Estimated annual tax: ${tax:.2f}"

    def suggest_investments(self):
        if self.age < 40:
            age_factor = "More growth-oriented"
        else:
            age_factor = "More conservative"
        
        if self.risk_tolerance == 'high':
            portfolio = "70% stocks, 20% bonds, 10% cash"
        elif self.risk_tolerance == 'medium':
            portfolio = "50% stocks, 40% bonds, 10% cash"
        else:
            portfolio = "30% stocks, 60% bonds, 10% cash"
        
        return f"Suggested investment portfolio: {portfolio} ({age_factor})"

    def suggest_emergency_fund(self):
        months = 6
        fund = self.expenses * months
        return f"Recommended emergency fund: ${fund:.2f} (6 months of expenses)"

    def suggest_debt_repayment(self):
        if self.debts > 0:
            return f"You should focus on repaying your debt of ${self.debts:.2f} before heavy investing."
        else:
            return "No debts detected. You can invest more aggressively."

    def suggest_goal_plan(self):
        if not self.goals:
            return "No goals set."
        
        plans = []
        for goal, (amount, years) in self.goals.items():
            monthly = amount / (years * 12)
            plans.append(f"To reach '{goal}' (${amount}) in {years} years, save ${monthly:.2f}/month.")
        return "\n".join(plans)


# --------------------------
# Frontend with Streamlit
# --------------------------
st.title("💰 Personal Financial Advisor")

st.sidebar.header("Enter your details")
income = st.sidebar.number_input("Annual Income ($)", min_value=0, value=60000)
expenses = st.sidebar.number_input("Annual Expenses ($)", min_value=0, value=30000)
age = st.sidebar.number_input("Age", min_value=18, max_value=100, value=30)
risk_tolerance = st.sidebar.selectbox("Risk Tolerance", ["low", "medium", "high"])
debts = st.sidebar.number_input("Total Debts ($)", min_value=0, value=10000)

st.sidebar.subheader("Financial Goals")
goals = {}
goal_name = st.sidebar.text_input("Goal name (e.g., Car, Retirement)")
goal_amount = st.sidebar.number_input("Goal amount ($)", min_value=0, value=20000)
goal_years = st.sidebar.number_input("Years to achieve goal", min_value=1, value=3)

if goal_name:
    goals[goal_name] = (goal_amount, goal_years)

advisor = FinancialAdvisor(income, expenses, age, risk_tolerance, debts, goals)

st.subheader("📊 Recommendations")
st.write(advisor.suggest_savings())
st.write(advisor.suggest_taxes())
st.write(advisor.suggest_investments())
st.write(advisor.suggest_emergency_fund())
st.write(advisor.suggest_debt_repayment())
st.write(advisor.suggest_goal_plan())



