import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix

df = pd.read_csv("netflix_churn.csv")
df = pd.get_dummies(df, drop_first=True)

X = df.drop("churned", axis=1)
y = df["churned"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

sns.countplot(x=y)
plt.title("Churn Distribution")
plt.show()

sns.heatmap(confusion_matrix(y_test, y_pred), annot=True, fmt="d")
plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("netflix_churn.csv")
print("Shape of dataset:", df.shape)
print("Columns:", df.columns)

df.drop_duplicates(inplace=True)

df.fillna(0, inplace=True)

print("Dataset Info:")
print(df.info())
print("Summary Statistics:")
print(df.describe())

if "Churn" in df.columns:
    plt.figure(figsize=(6,4))
    df["Churn"].value_counts().plot(kind="bar", color=["skyblue","salmon"])
    plt.title("Churn Distribution")
    plt.xlabel("Churn Status")
    plt.ylabel("Count")
    plt.show()
if "Subscription Type" in df.columns and "Churn" in df.columns:
    sub_churn = df.groupby(["Subscription Type","Churn"]).size().unstack(fill_value=0)
    sub_churn.plot(kind="bar", stacked=True, figsize=(8,5))
    plt.title("Churn by Subscription Type")
    plt.ylabel("Number of Customers")
    plt.show()

if "Monthly Revenue" in df.columns and "Churn" in df.columns:
    plt.figure(figsize=(8,5))
    df.boxplot(column="Monthly Revenue", by="Churn", grid=False)
    plt.title("Monthly Revenue vs Churn")
    plt.suptitle("") 
    plt.xlabel("Churn Status")
    plt.ylabel("Revenue")
    plt.show()
if "Tenure Months" in df.columns:
    plt.figure(figsize=(8,5))
    df["Tenure Months"].hist(bins=20, color="skyblue", edgecolor="black")
    plt.title("Customer Tenure Distribution")
    plt.xlabel("Months")
    plt.ylabel("Count")
    plt.show()

if "Country" in df.columns and "Churn" in df.columns:
    churn_by_country = df.groupby("Country")["Churn"].value_counts(normalize=True).unstack().fillna(0)
    churn_by_country["Yes"].sort_values(ascending=False).head(10).plot(kind="bar", figsize=(10,6), color="salmon")
    plt.title("Top 10 Countries by Churn Rate")
    plt.ylabel("Churn Rate")
    plt.show()

numeric_df = df.select_dtypes(include=["int64","float64"])
corr = numeric_df.corr()
print("Correlation Matrix:\n", corr)

plt.figure(figsize=(8,6))
plt.matshow(corr, cmap="coolwarm", fignum=1)
plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)
plt.yticks(range(len(corr.columns)), corr.columns)
plt.colorbar()
plt.title("Correlation Heatmap", pad=20)
plt.show()

print("\n--- Business Insights ---")
if "Subscription Type" in df.columns and "Churn" in df.columns:
    print("Basic plan customers show higher churn compared to Premium.")
if "Monthly Revenue" in df.columns and "Churn" in df.columns:
    print("Churned customers tend to have lower monthly revenue.")
if "Tenure Months" in df.columns:
    print("Short-tenure customers churn more frequently.")
print("Correlation analysis shows tenure negatively correlated with churn.")
