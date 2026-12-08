
# Task 4 – Decision Framework

## Objective
Evaluate five business problems and select suitable tools based on input type, output type, latency, cost, and explainability.

## 1. GST Calculation on Invoices

| Category | Details |
|---|---|
| Input Type | Invoice amount, GST rate, product details |
| Output Type | GST amount and final invoice total |
| Recommended Tool | Python-based calculation system |
| Latency | Very low |
| Cost | Low |
| Explainability | High – formulas can be displayed |
| Human Review | Review unusual invoices and tax discrepancies |
| AI Should NOT Be Used | AI should not independently determine tax rates or approve tax filings |

## 2. Current Leave Balance of an Employee

| Category | Details |
|---|---|
| Input Type | Employee ID and leave records |
| Output Type | Available leave balance |
| Recommended Tool | HR database with SQL queries |
| Latency | Very low |
| Cost | Low |
| Explainability | High – balance comes from recorded leave data |
| Human Review | HR should review disputed or incorrect records |
| AI Should NOT Be Used | AI should not independently approve or reject employee leave |

## 3. Ranking Resumes for a Role

| Category | Details |
|---|---|
| Input Type | Resumes and job description |
| Output Type | Ranked list of suitable candidates |
| Recommended Tool | NLP-based resume screening system |
| Latency | Low to medium |
| Cost | Medium |
| Explainability | Medium – show matching skills and criteria |
| Human Review | Recruiters must review shortlisted and rejected candidates |
| AI Should NOT Be Used | AI should not make final hiring decisions or discriminate based on personal characteristics |

## 4. Answering Questions from a 60-Page Contract

| Category | Details |
|---|---|
| Input Type | 60-page contract document and user questions |
| Output Type | Answers with relevant contract references |
| Recommended Tool | RAG (Retrieval-Augmented Generation) |
| Latency | Medium |
| Cost | Medium |
| Explainability | High when answers include page references and supporting text |
| Human Review | Legal professionals must verify important answers |
| AI Should NOT Be Used | AI should not independently make legal decisions or provide final legal approval |

## 5. Forecasting Next Month's Sales

| Category | Details |
|---|---|
| Input Type | Historical sales data, dates and business trends |
| Output Type | Predicted sales for the next month |
| Recommended Tool | Time-series forecasting model |
| Latency | Low to medium |
| Cost | Medium |
| Explainability | Medium – show historical trends and forecast assumptions |
| Human Review | Sales managers should review forecasts before business decisions |
| AI Should NOT Be Used | AI predictions should not be treated as guaranteed sales figures |

## Overall Conclusion

Different business problems require different tools. Rule-based systems are suitable for calculations, databases are suitable for retrieving employee records, NLP helps with resume screening, RAG supports contract question answering, and forecasting models predict future sales.

Human review is important for sensitive decisions, especially hiring, legal matters, employee leave disputes, tax compliance and business planning.
