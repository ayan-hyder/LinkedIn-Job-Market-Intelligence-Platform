import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

df = pd.read_csv("postings.csv")

# Keep top 100 job titles
top_titles = (
    df["title"]
    .value_counts()
    .head(100)
    .index
)

df = df[
    df["title"].isin(top_titles)
]

# Required columns
df = df[
    [
        "title",
        "formatted_experience_level",
        "formatted_work_type",
        "normalized_salary"
    ]
]

df = df.dropna()

# One-hot encoding
df = pd.get_dummies(
    df,
    columns=[
        "title",
        "formatted_experience_level",
        "formatted_work_type"
    ]
)

X = df.drop(
    "normalized_salary",
    axis=1
)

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

print("\nMAE:")
print(mean_absolute_error(y_test, predictions))

print("\nR2 Score:")
print(r2_score(y_test, predictions))