# Loan Approval Prediction System — Classification Task
### AI Problem Solving Assignment | Problem #10

An interactive web-based loan approval prediction system that uses a **rule-based Decision Tree classifier** to predict whether a loan applicant will be approved, with a detailed factor-by-factor breakdown.

---

## Problem Statement
A bank needs an AI-powered system to predict loan approval for applicants based on financial and personal attributes. The system classifies applicants as **Approved** or **Not Approved** and explains the reasoning.

---

## Algorithm Used: Decision Tree (Classification)

The classifier evaluates five key features and assigns a weighted score (0–100):

| Feature | Weight | Description |
|---------|--------|-------------|
| Credit Score | 30 pts | Financial creditworthiness (300–900) |
| Annual Income | 25 pts | Repayment capacity |
| Debt-to-Income Ratio | 20 pts | Existing financial burden |
| Employment Status | 15 pts | Stability of income source |
| Loan/Income Ratio | 10 pts | Size of loan relative to income |

**Decision Boundary:** Score ≥ 55 → Approved

### Risk Classification
| Probability | Risk Level |
|------------|------------|
| ≥ 80% | Low Risk |
| 55%–79% | Moderate Risk |
| < 55% | High Risk / Rejected |

---

## Project Structure
```
Loan_Approval/
├── app.py              # Flask backend — Decision Tree classifier
├── requirements.txt    # Python dependencies
├── README.md           # This file
└── templates/
    └── index.html      # Interactive prediction form with vis
```

---

## Execution Steps

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/AI_ProblemSolving_<RegisterNumber>.git
cd AI_ProblemSolving_<RegisterNumber>/Loan_Approval
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the application
```bash
python app.py
```

### 4. Open in browser
```
http://127.0.0.1:5000
```

---

## Features
- **Interactive form** — sliders for credit score and DTI ratio
- **Preset profiles** — Strong / Average / Weak applicant examples
- **Approval probability bar** with animated fill
- **Factor breakdown table** — each feature scored individually
- **Improvement suggestions** — actionable feedback for rejected applicants
- **Risk classification** — Low / Moderate / High Risk badge

---

## Sample Output

**Strong Profile:**
- Credit Score: 780 | Income: ₹12,00,000 | DTI: 12% | Salaried
- **Result: APPROVED** | Probability: 91% | Risk: Low

**Weak Profile:**
- Credit Score: 480 | Income: ₹1,80,000 | DTI: 65% | Unemployed
- **Result: NOT APPROVED** | Probability: 10% | Risk: High

---

## Team Members
| Name | Register Number |
|------|----------------|
| Member 1 | XXXXXXXX |
| Member 2 | XXXXXXXX |

---

## Submitted For
**Course:** Artificial Intelligence
**Problem:** #10 — Loan Approval Prediction System (Classification)
