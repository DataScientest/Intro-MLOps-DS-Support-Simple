import os
import pandas as pd
from sklearn.model_selection import train_test_split

def main():
    os.makedirs('data/processed', exist_ok=True)
    print("Processing data...")
    
    df = pd.read_csv('data/raw/iris.csv')
    X = df.drop(columns=['target'])
    y = df['target']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    train_df = pd.concat([X_train, y_train], axis=1)
    test_df = pd.concat([X_test, y_test], axis=1)
    
    train_df.to_csv('data/processed/train.csv', index=False)
    test_df.to_csv('data/processed/test.csv', index=False)
    
    print(f"Processed data saved. Train: {train_df.shape}, Test: {test_df.shape}")

if __name__ == '__main__':
    main()
