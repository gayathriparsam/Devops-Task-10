from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import joblib
import os

# Generate synthetic dataset
X, y = make_classification(
    n_samples=1000,
    n_features=4,
    n_classes=3,
    n_redundant=0,
    n_informative=4,
    random_state=42
)

# Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LogisticRegression(random_state=42, max_iter=1000)
model.fit(X_train, y_train)

# Save model in the same directory as this script
model_path = os.path.join(os.path.dirname(__file__), "model.pkl")
joblib.dump(model, model_path)
print(f"✅ Model trained and saved as {model_path}")

# Test loading the model
loaded_model = joblib.load(model_path)
score = loaded_model.score(X_test, y_test)
print(f"✅ Model accuracy: {score:.2f}")

# Test prediction with probabilities
y_pred = model.predict(X_test)
y_proba = model.predict_proba(X_test)
print(f"Model used: LogisticRegression")
print(f"Test accuracy: {score:.4f}")
print(f"Sample prediction probabilities: {y_proba[0]}")