import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

def main():
    os.makedirs('models', exist_ok=True)
    print("Training model...")
    
    train_df = pd.read_csv('data/processed/train.csv')
    X_train = train_df.drop(columns=['target'])
    y_train = train_df['target']
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    model_path = 'models/model.pkl'
    joblib.dump(model, model_path)
    print(f"Model saved to {model_path}")

if __name__ == '__main__':
    main()
