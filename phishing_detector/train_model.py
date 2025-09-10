import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# Load dataset
data = pd.read_csv("Phishing_Legitimate_full.csv")

# Features (X) = all except 'CLASS_LABEL'
# Target (y) = 'CLASS_LABEL'
X = data.drop(columns=["CLASS_LABEL", "id"])  # also drop 'id' since it's just an index
y = data["CLASS_LABEL"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"✅ Model trained successfully with accuracy: {accuracy * 100:.2f}%")

# Save model
joblib.dump(model, "phishing_model.pkl")
print("💾 Model saved as phishing_model.pkl")
