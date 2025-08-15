from reportlab.pdfgen import canvas
import os 

def generate_report(variance):
    # Generate financial health suggestions based on budget variance.
    suggestions = []
    total_savings = 0

    for cat, stats in variance.items():
        diff = stats['difference']
        if diff > 0:
            total_savings += diff
            suggestions.append(f'Under budget on {cat} by ${diff:,.2f}.Well done!')
        elif diff < 0:
            suggestions.append(f'Overspent on {cat} by ${abs(diff):,.2f}. Consider reducing spending.')
        else:
            suggestions.append(f'Spent exactly the budget on {cat}. Good budgeting!')

    
    if total_savings > 0:
        suggestions.append(f'Total savings this period: ${total_savings:,.2f}. Great job!')
    return suggestions

def export_to_pdf(variance, filename='reports/budget_report.pdf'):
    # Export Budget variance report to PDF 
    if not os.path.exists('reports'):
        os.makedirs('reports')
    c = canvas.Canvas(filename)
    c.setFont('Helvetica', 12)
    y = 750
    c.drawString(100, 800, 'Budget Variance Report')
    for cat, stats in variance.items():
        text = f'{cat}: Spent ${stats['spent']:,.2f}, Budget ${stats['budget']:,.2f}, Diff ${stats['difference']:,.2f}'
        c.drawString(100, y, text)
        y -= 20
    c.save() # Use SaveToFile if customized
    print(f'Report exported to {filename}')