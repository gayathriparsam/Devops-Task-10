import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import joblib
import os
import random

def generate_student_data(n_samples=1000):
    """
    Generate synthetic student dataset for performance prediction
    Features: [Study Hours per Week, Attendance Rate %, Assignment Completion %, Participation Score (1-10)]
    """
    np.random.seed(42)
    random.seed(42)
    
    # Generate realistic student features
    study_hours = np.random.normal(15, 8, n_samples)  # Study hours per week
    study_hours = np.clip(study_hours, 0, 40)  # Realistic range: 0-40 hours
    
    attendance = np.random.normal(80, 15, n_samples)  # Attendance percentage
    attendance = np.clip(attendance, 0, 100)
    
    assignments = np.random.normal(75, 20, n_samples)  # Assignment completion percentage
    assignments = np.clip(assignments, 0, 100)
    
    participation = np.random.randint(1, 11, n_samples)  # Participation score 1-10
    
    # Create features matrix
    X = np.column_stack([study_hours, attendance, assignments, participation])
    
    # Generate labels based on realistic educational patterns
    # Grade A (0): High in all areas
    # Grade B/C (1): Moderate in most areas
    # Grade D/F (2): Low in multiple areas
    y = []
    for i in range(n_samples):
        study, attend, assign, part = X[i]
        
        # Calculate a weighted educational score
        score = (study/40)*0.3 + (attend/100)*0.3 + (assign/100)*0.3 + (part/10)*0.1
        
        # Add some randomness to make it more realistic
        score += np.random.normal(0, 0.1)
        
        # Assign grade based on educational performance patterns
        if score >= 0.8:
            y.append(0)  # Grade A (Excellent)
        elif score >= 0.6:
            y.append(1)  # Grade B/C (Average)
        else:
            y.append(2)  # Grade D/F (Needs Support)
    
    return X, np.array(y)

def main():
    print("🎓 Training Student Performance Prediction Model...")
    
    # Generate dataset
    X, y = generate_student_data(1000)
    
    # Split the dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Train model
    model = LogisticRegression(random_state=42, max_iter=1000)
    model.fit(X_train, y_train)
    
    # Save model in the same directory as this script
    model_path = os.path.join(os.path.dirname(__file__), "student_model.pkl")
    joblib.dump(model, model_path)
    print(f"✅ Student Performance Model trained and saved as {model_path}")
    
    # Test loading the model
    loaded_model = joblib.load(model_path)
    score = loaded_model.score(X_test, y_test)
    print(f"✅ Model accuracy: {score:.2f}")
    
    # Test prediction with probabilities
    y_pred = model.predict(X_test)
    y_proba = model.predict_proba(X_test)
    
    print(f"\n📊 Model Performance:")
    print(f"Model used: LogisticRegression for Student Performance Prediction")
    print(f"Test accuracy: {score:.4f}")
    print(f"Sample prediction probabilities: {y_proba[0]}")
    
    print(f"\n📚 Feature descriptions:")
    print(f"1. Study Hours per Week (0-40 hours)")
    print(f"2. Attendance Rate (%)")
    print(f"3. Assignment Completion (%)")
    print(f"4. Participation Score (1-10)")
    
    print(f"\n🏆 Grade predictions:")
    print(f"0: Grade A (Excellent)")
    print(f"1: Grade B/C (Average)")
    print(f"2: Grade D/F (Needs Support)")
    
    # Test with a few example students
    print(f"\n🔍 Example Predictions:")
    
    # Example 1: High-performing student
    excellent_student = np.array([[35, 95, 98, 9]])  # High in all areas
    pred = model.predict(excellent_student)
    proba = model.predict_proba(excellent_student)
    confidence = np.max(proba)
    print(f"Student with [35h study, 95% attendance, 98% assignments, 9 participation] → Grade {pred[0]} (Confidence: {confidence:.2f})")
    
    # Example 2: Average student
    average_student = np.array([[15, 75, 70, 5]])  # Moderate in all areas
    pred = model.predict(average_student)
    proba = model.predict_proba(average_student)
    confidence = np.max(proba)
    print(f"Student with [15h study, 75% attendance, 70% assignments, 5 participation] → Grade {pred[0]} (Confidence: {confidence:.2f})")
    
    # Example 3: Struggling student
    struggling_student = np.array([[5, 50, 40, 3]])  # Low in all areas
    pred = model.predict(struggling_student)
    proba = model.predict_proba(struggling_student)
    confidence = np.max(proba)
    print(f"Student with [5h study, 50% attendance, 40% assignments, 3 participation] → Grade {pred[0]} (Confidence: {confidence:.2f})")

if __name__ == "__main__":
    main()