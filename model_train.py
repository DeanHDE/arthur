import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

# --- Load data ---
df = pd.read_csv('your_file.csv')  # Replace with your CSV path

# --- Create target column ---
df['is_over_one'] = (df['pnl'] > 1).astype(int)

# --- Drop rows with missing values (quick & dirty) ---
df = df.dropna()

# --- Prepare features and target ---
X = df.drop(columns=['is_over_one', 'pnl'])  # Drop target and derived col
y = df['is_over_one']

# --- Train/test split ---
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# --- Train model ---
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

# --- Evaluate ---
y_pred = clf.predict(X_test)
print(classification_report(y_test, y_pred))
