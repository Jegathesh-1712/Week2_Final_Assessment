
# Task 1 – Support Ticket Classification

## 1. Project Overview
This project focuses on cleaning support ticket data,
analyzing ticket categories, and building machine
learning models to classify support tickets.

## 2. Data Cleaning
- Original dataset: 46 rows
- Missing category values handled
- Inconsistent category casing handled
- 8 duplicate records removed
- Clean dataset: 38 rows

## 3. Machine Learning Models

### Baseline Model
- Accuracy: 0.50
- Macro F1: 0.2222

### Logistic Regression
- Accuracy: 0.625
- Macro F1: 0.4889

## 4. Misclassification Analysis
Three misclassified tickets were examined.
Reasons were documented based on overlapping
ticket wording and category similarities.

## 5. KMeans Clustering
Three clusters were identified:

- Cluster 0: 26 tickets – Billing
- Cluster 1: 8 tickets – Account
- Cluster 2: 4 tickets – Technical

## 6. Project Files
- task1.py
- tickets_raw.csv
- tickets_clean.csv
- README.md

## 7. Conclusion
The project demonstrates data cleaning,
classification model evaluation, error analysis,
and unsupervised clustering of support tickets.
