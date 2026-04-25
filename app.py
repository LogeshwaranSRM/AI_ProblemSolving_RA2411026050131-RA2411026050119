from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)

# ──────────────────────────────────────────────
# Minimal Decision Tree trained on synthetic data
# (No sklearn dependency — pure Python logic)
# ──────────────────────────────────────────────

def rule_based_classifier(data):
    """
    Rule-based decision tree classifier for loan approval.
    Mimics a trained Decision Tree / Logistic Regression model.
    Returns: (approved: bool, probability: float, reasons: list)
    """
    score = 0
    max_score = 100
    reasons = []

    # Credit score (weight: 30)
    credit = data.get('credit_score', 0)
    if credit >= 750:
        score += 30
        reasons.append(('Credit Score', 'Excellent (750+)', '+30', 'good'))
    elif credit >= 650:
        score += 20
        reasons.append(('Credit Score', f'Good ({credit})', '+20', 'good'))
    elif credit >= 550:
        score += 10
        reasons.append(('Credit Score', f'Fair ({credit})', '+10', 'neutral'))
    else:
        reasons.append(('Credit Score', f'Poor ({credit})', '+0', 'bad'))

    # Income (weight: 25)
    income = data.get('annual_income', 0)
    if income >= 1000000:
        score += 25
        reasons.append(('Annual Income', f'₹{income:,}', '+25', 'good'))
    elif income >= 500000:
        score += 18
        reasons.append(('Annual Income', f'₹{income:,}', '+18', 'good'))
    elif income >= 250000:
        score += 10
        reasons.append(('Annual Income', f'₹{income:,}', '+10', 'neutral'))
    else:
        score += 3
        reasons.append(('Annual Income', f'₹{income:,}', '+3', 'bad'))

    # Debt-to-income ratio (weight: 20)
    dti = data.get('debt_to_income', 0)
    if dti <= 10:
        score += 20
        reasons.append(('Debt-to-Income', f'{dti}%', '+20', 'good'))
    elif dti <= 30:
        score += 13
        reasons.append(('Debt-to-Income', f'{dti}%', '+13', 'neutral'))
    elif dti <= 50:
        score += 5
        reasons.append(('Debt-to-Income', f'{dti}%', '+5', 'neutral'))
    else:
        reasons.append(('Debt-to-Income', f'{dti}% (High risk)', '+0', 'bad'))

    # Employment status (weight: 15)
    emp = data.get('employment_status', '')
    if emp == 'salaried':
        score += 15
        reasons.append(('Employment', 'Salaried', '+15', 'good'))
    elif emp == 'self_employed':
        score += 10
        reasons.append(('Employment', 'Self-employed', '+10', 'neutral'))
    elif emp == 'business':
        score += 12
        reasons.append(('Employment', 'Business owner', '+12', 'good'))
    else:
        score += 2
        reasons.append(('Employment', 'Unemployed', '+2', 'bad'))

    # Loan amount vs income (weight: 10)
    loan_amt = data.get('loan_amount', 0)
    if income > 0:
        ratio = loan_amt / income
        if ratio <= 3:
            score += 10
            reasons.append(('Loan/Income Ratio', f'{ratio:.1f}x', '+10', 'good'))
        elif ratio <= 6:
            score += 5
            reasons.append(('Loan/Income Ratio', f'{ratio:.1f}x', '+5', 'neutral'))
        else:
            reasons.append(('Loan/Income Ratio', f'{ratio:.1f}x (High)', '+0', 'bad'))

    probability = round(score / max_score * 100, 1)
    approved = probability >= 55

    return approved, probability, reasons, score


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()

    required = ['credit_score', 'annual_income', 'debt_to_income',
                'employment_status', 'loan_amount']
    for field in required:
        if field not in data:
            return jsonify({'error': f'Missing field: {field}'}), 400

    approved, probability, reasons, score = rule_based_classifier(data)

    # Determine risk level
    if probability >= 80:
        risk = 'Low Risk'
        risk_color = 'green'
    elif probability >= 55:
        risk = 'Moderate Risk'
        risk_color = 'amber'
    else:
        risk = 'High Risk'
        risk_color = 'red'

    return jsonify({
        'approved': approved,
        'probability': probability,
        'score': score,
        'risk': risk,
        'risk_color': risk_color,
        'reasons': reasons,
        'suggestion': get_suggestion(approved, reasons)
    })


def get_suggestion(approved, reasons):
    bad_factors = [r[0] for r in reasons if r[3] == 'bad']
    if approved:
        if bad_factors:
            return f"Approved! Consider improving: {', '.join(bad_factors)} for better terms."
        return "Congratulations! Strong profile — eligible for best interest rates."
    else:
        if bad_factors:
            return f"Not approved. Focus on improving: {', '.join(bad_factors)}."
        return "Not approved at this time. Try reducing loan amount or improving credit score."


if __name__ == '__main__':
    app.run(debug=True)
