import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.preprocessing import LabelEncoder

df = pd.read_csv("postings.csv")

columns = [
    "title",
    "formatted_experience_level",
    "formatted_work_type",
    "company_name",
    "location",
    "normalized_salary"
]

df = df[columns]
df = df.dropna()

encoders = {}

for col in [
    "title",
    "formatted_experience_level",
    "formatted_work_type",
    "company_name",
    "location"
]:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col].astype(str))
    encoders[col] = le

X = df.drop("normalized_salary", axis=1)
y = df["normalized_salary"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

mae = mean_absolute_error(
    y_test,
    predictions
)

print("\nMean Absolute Error:")
print(mae)

print("\nModel Score:")
print(model.score(X_test, y_test))