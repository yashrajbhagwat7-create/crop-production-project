import pandas as pd
df =pd.read_csv("data/datafile(1).csv")

print(df.head())
print(df.shape)
print(df.columns)

df.columns = [
    "crop",
    "state",
    "cost_cultivation_A2FL",
    "cost_cultivation_C2",
    "cost_production",
    "yield"
]

df.head()

df.info()
df.describe()

df.isnull().sum()

from sklearn.preprocessing import LabelEncoder

encoder = LabelEncoder()

df["crop"] = encoder.fit_transform(df["crop"])
df["state"] = encoder.fit_transform(df["state"])

X = df.drop("yield", axis=1)
y = df["yield"]
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

from sklearn.ensemble import RandomForestRegressor

model = RandomForestRegressor()

model.fit(X_train, y_train)
predictions = model.predict(X_test)

from sklearn.metrics import mean_absolute_error, r2_score

print("MAE:", mean_absolute_error(y_test, predictions))
print("R2 Score:", r2_score(y_test, predictions))

importance = model.feature_importances_

importance_df = pd.DataFrame({
    "feature": X.columns,
    "importance": importance
})

importance_df = importance_df.sort_values(by="importance", ascending=False)

print(importance_df)

import matplotlib.pyplot as plt

importance_df.plot(
    x="feature",
    y="importance",
    kind="bar",
    title="Feature Importance for Crop Yield Prediction"
)

plt.show()