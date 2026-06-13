import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.preprocessing import LabelEncoder

# Load data
df = pd.read_csv("postings.csv")

# Keep required columns
df = df[
    [
        "formatted_experience_level",
        "formatted_work_type",
        "location",
        "normalized_salary"
    ]
]

# Remove missing values
df = df.dropna()

# Encode categorical columns
le_exp = LabelEncoder()
le_work = LabelEncoder()
le_loc = LabelEncoder()

df["formatted_experience_level"] = le_exp.fit_transform(
    df["formatted_experience_level"]
)

df["formatted_work_type"] = le_work.fit_transform(
    df["formatted_work_type"]
)

df["location"] = le_loc.fit_transform(
    df["location"]
)

# Features and target
X = df.drop("normalized_salary", axis=1)
y = df["normalized_salary"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Prediction
predictions = model.predict(X_test)

# Accuracy
mae = mean_absolute_error(
    y_test,
    predictions
)

print("\nMean Absolute Error:")
print(mae)