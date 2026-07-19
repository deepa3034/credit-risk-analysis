import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#Data Loading
df=pd.read_excel(r'C:\Users\user\Downloads\Credit_Card_Delinquency_Raw.xlsx')
print(df)

#Basic Data Inspection

print(df.head())#Display Top Rows

print(df.tail())#Display Bottom Rows

print(df.dtypes)#Display Data Type

print(df.describe())#Summary Statistics

print(df.info())#Display Index,Column and data

#Data Cleaning

print(df.isnull().sum())

print(df.duplicated().sum())

print(df.describe())

print(df["Delinquent_Account"].value_counts())

#Remove duplicates
print("Before:", df.shape)

df.drop_duplicates(inplace=True)

print("After:", df.shape)

#checking for missing values
print(df.isnull().sum())

#filling Missing Values
df["Annual_Income"]=df["Annual_Income"].fillna(df["Annual_Income"].median())
df["Credit_Score"]=df["Credit_Score"].fillna(df["Credit_Score"].median())
df["Loan_Balance"]=df["Loan_Balance"].fillna(df["Loan_Balance"].median())

print(df.isnull().sum())

#checking age group
print(df["Age"].min())
print(df["Age"].max())

print(df[df["Age"] < 18])

df.loc[df["Age"]<18,"Age"]=df["Age"].median()

print(df["Age"].min())
print(df["Age"].max())

#checking credit score
print(df["Credit_Score"].max())#valid credit score should generally be between 300 and 850

df.loc[df["Credit_Score"] > 850, "Credit_Score"] = df["Credit_Score"].median()
print(df["Credit_Score"].max())

#Standardize Text Values
print(df["Gender"].unique())

df["Gender"] = df["Gender"].str.strip().str.title()
print(df["Gender"].unique())

print(df["Employment_Status"].unique())

df["Employment_Status"]=df["Employment_Status"].str.strip().str.title()
print(df["Employment_Status"].unique())

#Final Verification
print(df.info())
print(df.describe())
print(df.isnull().sum())

#Saving the cleaned Dataset
df.to_excel("Credit_Card_Delinquency_Cleaned.xlsx", index=False)

#Loading the cleaned dataset
df=pd.read_excel("Credit_Card_Delinquency_Cleaned.xlsx")
print(df)

#Understand the Target Variable
plt.figure(figsize=(6,4))

sns.countplot(x="Delinquent_Account", data=df)

plt.title("Distribution of Delinquent Accounts")
plt.xlabel("Delinquent Account")
plt.ylabel("Number of Customers")

plt.show()


#Credit Score vs Delinquency
plt.figure(figsize=(8,5))

sns.boxplot(x="Delinquent_Account",
            y="Credit_Score",
            data=df)

plt.title("Credit Score vs Delinquency")

plt.show()

#Missed Payments vs Delinquency
plt.figure(figsize=(8,5))

sns.boxplot(x="Delinquent_Account",
            y="Missed_Payments",
            data=df)

plt.title("Missed Payments vs Delinquency")

plt.show()

#Credit Utilization vs Delinquency
plt.figure(figsize=(8,5))

sns.boxplot(x="Delinquent_Account",
            y="Credit_Utilization",
            data=df)

plt.title("Credit Utilization vs Delinquency")

plt.show()

#Debt-to-Income Ratio vs Delinquency
plt.figure(figsize=(8,5))

sns.boxplot(x="Delinquent_Account",
            y="Debt_to_Income_Ratio",
            data=df)

plt.title("Debt-to-Income Ratio vs Delinquency")

plt.show()


#Income vs Delinquency
plt.figure(figsize=(8,5))

sns.boxplot(x="Delinquent_Account",
            y="Annual_Income",
            data=df)

plt.title("Income vs Delinquency")

plt.show()


#Employment Status vs Delinquency
plt.figure(figsize=(8,5))

sns.countplot(x="Employment_Status",
              hue="Delinquent_Account",
              data=df)

plt.title("Employment Status vs Delinquency")



plt.show()

#Employment Status
# Create a frequency table
employment = pd.crosstab(df["Employment_Status"], df["Delinquent_Account"])

# Plot
employment.plot(kind="bar", figsize=(8,5))

plt.title("Employment Status vs Delinquency")
plt.xlabel("Employment Status")
plt.ylabel("Number of Customers")
plt.xticks(rotation=15)
plt.legend(["Not Delinquent", "Delinquent"])
plt.show()

#Credit Card Type

# Create a frequency table
Credit = pd.crosstab(df["Credit_Card_Type"], df["Delinquent_Account"])

# Plot
Credit.plot(kind="bar", figsize=(8,5))

plt.title("Credit_Card_Type vs Delinquency")
plt.xlabel("Credit Card Type")
plt.ylabel("Number of Customers")
plt.xticks(rotation=15)
plt.legend(["Not Delinquent", "Delinquent"])
plt.show()

#correlation matrix
plt.figure(figsize=(10,8))

corr = df.select_dtypes(include=['int64','float64']).corr()

sns.heatmap(corr,
            annot=True,
            cmap="coolwarm",
            fmt=".2f")

plt.title("Correlation Matrix")

plt.show()
'''The correlation heatmap shows that Missed Payments (0.45) has the strongest positive relationship with delinquent accounts,
indicating that customers who miss more payments are more likely to become delinquent.
Debt-to-Income Ratio (0.32) and Credit Utilization (0.27) also show positive relationships with delinquency. Credit Score (-0.31) has a moderate negative relationship,
suggesting that customers with higher credit scores are less likely to become delinquent. Other variables such as Age, Annual Income, Loan Balance, and Account Tenure
have weak or negligible correlations with delinquency.'''
















