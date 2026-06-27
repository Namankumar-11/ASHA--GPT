import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score
import joblib

# Load cleaned dataset
df = pd.read_csv("cleaned_feedback.csv")
print("✅ Cleaned data loaded successfully!")
print(df.head())

# Drop rows where clean_text is missing or blank
df = df.dropna(subset=['clean_text'])
df = df[df['clean_text'].str.strip() != '']

# Define features and labels
X = df['clean_text']
y = df['target']

# Split into train/test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Vectorize text
vectorizer = CountVectorizer(stop_words='english', max_features=5000)
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# Train Naive Bayes model
model = MultinomialNB()
model.fit(X_train_vec, y_train)

# Evaluate
y_pred = model.predict(X_test_vec)
acc = accuracy_score(y_test, y_pred)

print(f"\n✅ Model trained successfully! Accuracy: {acc:.2f}")

# Save model & vectorizer
joblib.dump(model, "sentiment_model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")

print("\n📁 Model saved as 'sentiment_model.pkl' and 'vectorizer.pkl'")
