from collections import defaultdict
from datetime import datetime

def categorize_expense(expenses):
    # Group expenses by category.
    categories = defaultdict(list)
    for exp in expenses:
        categories[exp['category']].append(exp)
    return categories

def monthly_summary(expenses):
    #Summarize expenses by month.
    summary = defaultdict(float)
    for exp in expenses:
        key = exp['date'].strftime('%Y-%m')
        summary[key] += exp['amount']
    return dict(summary)

def yearly_summary(expenses):
    # Summarize expenses by year.
    summary = defaultdict(float)
    for exp in expenses:
        key = exp['date'].strftime('%Y')
        summary[key] += exp['amount']
    return dict(summary)

def trend_analysis(expenses):
    # Analyze month-to-month spending trends.
    monthly = monthly_summary(expenses)
    sorted_months = sorted(monthly.keys())
    trends = []
    for i in range(1, len(sorted_months)):
        prev = monthly[sorted_months[i-1]]
        curr = monthly[sorted_months[i]]
        change = curr - prev
        percent_change = (change / prev) * 100 if prev else 0
        trends.append({
            'month': sorted_months[i],
            'change': change,
            'percent_change': round(percent_change, 2)
        })
    return trends 

def budget_variance(categories, budget_goals):
    # Calclate variance between spending and budget goals.
    variance = {}
    for cat, items in categories.items():
        total = sum(i['amount']for i in items)
        goal = budget_goals.get(cat, 0)
        variance[cat] = {
            'spent': total,
            'budget': goal,
            'difference': goal - total
        }

        # Include categories with no spending
        for cat, goal in budget_goals.items():
            if cat not in variance:
                variance[cat] = {'spent': 0, 'budget': goal, 'difference':goal}
    return variance 
