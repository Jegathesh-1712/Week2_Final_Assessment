
import pandas as pd

# 1. Create 38 unique support tickets
tickets = [
    ("Incorrect invoice amount", "Billing"),
    ("Charged twice for subscription", "Billing"),
    ("Extra charge on monthly bill", "Billing"),
    ("Payment failed but money deducted", "Billing"),
    ("Request for payment refund", "Billing"),
    ("Need a copy of invoice", "Billing"),
    ("Incorrect subscription renewal", "Billing"),
    ("Cannot download payment receipt", "Billing"),
    ("Late payment fee issue", "Billing"),
    ("Update billing address", "Billing"),
    ("Credit card payment not reflected", "Billing"),
    ("Cancel duplicate invoice", "Billing"),
    ("Monthly bill higher than expected", "Billing"),

    ("Laptop keeps restarting", "Technical"),
    ("Application crashes on opening", "Technical"),
    ("Cannot connect to company VPN", "Technical"),
    ("Website displays server error", "Technical"),
    ("Printer is not working", "Technical"),
    ("Software installation failing", "Technical"),
    ("Computer screen is frozen", "Technical"),
    ("Unable to upload documents", "Technical"),
    ("Application running slowly", "Technical"),
    ("Dashboard displays an error", "Technical"),
    ("Keyboard is not responding", "Technical"),
    ("Login page is not loading", "Technical"),
    ("Email application keeps crashing", "Technical"),

    ("Forgot account password", "Account"),
    ("Unlock employee account", "Account"),
    ("Change registered email address", "Account"),
    ("Account temporarily suspended", "Account"),
    ("Update profile details", "Account"),
    ("Cannot access employee account", "Account"),
    ("Reset account password", "Account"),
    ("Deactivate old account", "Account"),
    ("Account verification pending", "Account"),
    ("Update registered phone number", "Account"),
    ("Restore disabled account", "Account"),
    ("Cannot access profile settings", "Account")
]

df = pd.DataFrame(tickets, columns=["text", "category"])

# 2. Add 5 missing category values
for i in [0, 3, 14, 20, 29]:
    df.loc[i, "category"] = None

# 3. Add inconsistent casing
df.loc[1, "category"] = "billing"
df.loc[16, "category"] = "TECHNICAL"
df.loc[27, "category"] = "account"

# 4. Add 8 duplicate records
duplicates = df.iloc[[5, 8, 15, 18, 24, 30, 34, 37]].copy()
df = pd.concat([df, duplicates], ignore_index=True)

# 5. Save raw dataset
df.to_csv("tickets_raw.csv", index=False)

# 6. Audit raw dataset
print("BEFORE CLEANING")
print("Total rows:", len(df))
print("Missing values:\n", df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())
print("Category balance:\n", df["category"].value_counts(dropna=False))

# 7. Clean the data
clean_df = df.copy()

clean_df["text"] = clean_df["text"].fillna("Description unavailable")
clean_df["category"] = clean_df["category"].str.strip().str.title()

clean_df["category"] = clean_df["category"].fillna(
    clean_df["category"].mode()[0]
)

clean_df["text"] = clean_df["text"].str.strip()
clean_df = clean_df.drop_duplicates().reset_index(drop=True)

# 8. Save clean dataset
clean_df.to_csv("tickets_clean.csv", index=False)

# 9. Before and after summary
print("\nAFTER CLEANING")
print("Total rows:", len(clean_df))
print("Missing values:", clean_df.isnull().sum().sum())
print("Duplicate rows:", clean_df.duplicated().sum())

print("\nDATA CLEANING SUMMARY")
print("Before:", len(df))
print("After:", len(clean_df))
print("Rows removed:", len(df) - len(clean_df))

print("\nCleaned category balance:")
print(clean_df["category"].value_counts())

# STEP 6: MACHINE LEARNING MODELS

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix
from sklearn.cluster import KMeans

# Load cleaned dataset
clean_df = pd.read_csv("tickets_clean.csv")

X = clean_df["text"].fillna("")
y = clean_df["category"]

# 80/20 train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Convert text into TF-IDF features
vectorizer = TfidfVectorizer()
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

labels = sorted(y.unique())

# MODEL 1: BASELINE
baseline = DummyClassifier(strategy="most_frequent")
baseline.fit(X_train_tfidf, y_train)

baseline_pred = baseline.predict(X_test_tfidf)

print("\nBASELINE MODEL")
print("Accuracy:", accuracy_score(y_test, baseline_pred))
print("Macro F1:", f1_score(y_test, baseline_pred, average="macro"))
print("Confusion Matrix:")
print(confusion_matrix(y_test, baseline_pred, labels=labels))

# MODEL 2: LOGISTIC REGRESSION
model = LogisticRegression(max_iter=1000)
model.fit(X_train_tfidf, y_train)

model_pred = model.predict(X_test_tfidf)

print("\nLOGISTIC REGRESSION MODEL")
print("Accuracy:", accuracy_score(y_test, model_pred))
print("Macro F1:", f1_score(y_test, model_pred, average="macro"))
print("Confusion Matrix:")
print(confusion_matrix(y_test, model_pred, labels=labels))

# SHOW 3 MISCLASSIFIED TICKETS
results = pd.DataFrame({
    "text": X_test.values,
    "actual": y_test.values,
    "predicted": model_pred
})

misclassified = results[
    results["actual"] != results["predicted"]
]

print("\nMISCLASSIFIED TICKETS")
print(misclassified.head(3).to_string(index=False))

# STEP 7: KMEANS CLUSTERING
# KMeans does not use category labels for training

cluster_vectorizer = TfidfVectorizer()
all_tfidf = cluster_vectorizer.fit_transform(X)

kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

clusters = kmeans.fit_predict(all_tfidf)

cluster_results = pd.DataFrame({
    "cluster": clusters,
    "actual_category": y.values
})

print("\nKMEANS CLUSTER COMPARISON")
print(pd.crosstab(
    cluster_results["cluster"],
    cluster_results["actual_category"]
))

# Three observations about the clusters
print("\nCLUSTER OBSERVATIONS")

for cluster_id in sorted(cluster_results["cluster"].unique()):
    group = cluster_results[
        cluster_results["cluster"] == cluster_id
    ]
    dominant = group["actual_category"].mode()[0]

    print(
        f"Cluster {cluster_id}: {len(group)} tickets; "
        f"most common real category is {dominant}."
    )

# STEP 8: MISCLASSIFICATION ANALYSIS

print("\nMISCLASSIFICATION ANALYSIS")

for _, row in misclassified.head(3).iterrows():
    print("\nTicket:", row["text"])
    print("Actual:", row["actual"])
    print("Predicted:", row["predicted"])
    print(
        "Reason: The ticket contains wording that may overlap "
        "with another category, making classification difficult."
    )

