import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
from sklearn.ensemble import HistGradientBoostingRegressor

# Step 1 Load the data
train = pd.read_csv("fall2026_kaggle_linear_regression_challenge_train.csv")
test = pd.read_csv("fall2026_kaggle_linear_regression_challenge_test.csv")

# Step 2 Split into features (X) and target (y)
feature_cols = [f"x{i}" for i in range(20)]   # x0 ~ x19
X = train[feature_cols]
y = train["target"]
X_test = test[feature_cols]

# Step 3 Fill missing values with each column's median
medians = X.median()
X = X.fillna(medians)
X_test = X_test.fillna(medians)   # use the train medians for the test set too

# Feature engineering multiply every feature by x17 and by x11
# I first ran this with USE_BONUS = False, then switched to True to compare scores. True scored higher!
USE_BONUS = True
if USE_BONUS:
    for col in feature_cols:
        X[col + "_x17"] = X[col] * X["x17"]
        X[col + "_x11"] = X[col] * X["x11"]
        X_test[col + "_x17"] = X_test[col] * X_test["x17"]
        X_test[col + "_x11"] = X_test[col] * X_test["x11"]

# Step 4 Check the score on a hold-out set
# Train on 80% of the training data, validate on the remaining 20%
X_tr, X_val, y_tr, y_val = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression()
model.fit(X_tr, y_tr)
print("Validation R2:", round(r2_score(y_val, model.predict(X_val)), 4))

# Step 5 Retrain both models on the full training data
model.fit(X, y)                                   # linear model (v1)

tree = HistGradientBoostingRegressor(random_state=0)
tree.fit(train[feature_cols], y)                  # tree model (handles missing values on its own)

# Step 6: Blend the two models 80:20 and save the submission
pred = 0.8 * model.predict(X_test) + 0.2 * tree.predict(test[feature_cols])
submission = pd.DataFrame({"Id": test["Id"], "target": pred})
submission.to_csv("submission4.csv", index=False)
print("Saved submission4.csv", submission.shape)
