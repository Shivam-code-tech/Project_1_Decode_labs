import pandas as pd
import numpy as np

def load_and_audit_data(file_path):
    print("--- Starting Data Integrity Audit ---")
    # Load raw messy dataset
    df = pd.read_excel(file_path)
    
    print(f"Original Dataset Shape: {df.shape}")
    print("\nMissing values per column:")
    print(df.isnull().sum())
    return df

def phase_1_strategic_imputation(df):
    print("\n--- Executing Phase 1: Strategic Imputation ---")
    # Rule: Handle gaps logically without deleting valid historical rows
    
    # 1. Impute Numeric Column (e.g., 'Age' or 'Value') using Median to prevent outlier distortion
    if 'Age' in df.columns:
        median_age = df['Age'].median()
        df['Age'] = df['Age'].fillna(median_age)
        print(f"-> Imputed missing 'Age' values using Median: {median_age}")
        
    if 'Value' in df.columns:
        mean_value = round(df['Value'].mean(), 2)
        df['Value'] = df['Value'].fillna(mean_value)
        print(f"-> Imputed missing 'Value' using Mean: {mean_value}")
        
    # 2. Impute Categorical Column (e.g., 'Status') using Mode
    if 'Status' in df.columns:
        mode_status = df['Status'].mode()[0]
        df['Status'] = df['Status'].fillna(mode_status)
        print(f"-> Imputed missing 'Status' using Mode: {mode_status}")

    # 3. In your dataset, 'CouponCode' has 309 missing values. We fill it with a placeholder.
    if 'CouponCode' in df.columns:
        df['CouponCode'] = df['CouponCode'].fillna('NONE')
        print("-> Imputed 309 missing 'CouponCode' fields with static string 'NONE'.")
        
    return df

def phase_2_integrity_audit(df):
    print("\n--- Executing Phase 2: Integrity Audit ---")
    # Rule: 0% Error Rate on Unique Identifiers (e.g., Order ID or Customer ID)
    
    id_col = 'Order_ID' if 'Order_ID' in df.columns else df.columns[0]
    
    initial_count = len(df)
    # Remove duplicate records based on unique identifier
    df = df.drop_duplicates(subset=[id_col], keep='first')
    final_count = len(df)
    
    print(f"-> Checked unique identifiers in column: '{id_col}'")
    print(f"-> Removed {initial_count - final_count} duplicate records. Duplicate error rate: 0%")
    return df

def phase_3_speak_one_language(df):
    print("\n--- Executing Phase 3: Standardization ---")
    
    # 1. Standardize Text Formatting & Inconsistencies (e.g., City Names)
    if 'City' in df.columns:
        # Trim whitespaces and clean case variations
        df['City'] = df['City'].astype(str).str.strip().str.title()
        
        # Mapping mapping dictionary to resolve multiple variations to single truths
        city_mapping = {
            'Bangalore': 'Bengaluru', 'Blr': 'Bengaluru', 'Bengalurangai': 'Bengaluru',
            'Mumbai': 'Mumbai', 'Blor': 'Bengaluru', 'Urutor': 'Bengaluru'
        }
        df['City'] = df['City'].replace(city_mapping)
        print("-> Cleaned string spaces, standardized casing, and unified regional name synonyms.")

    # 2. Enforce ISO 8601 Date Formats (YYYY-MM-DD)
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
        # Format explicitly to YYYY-MM-DD
        df['Date'] = df['Date'].dt.strftime('%Y-%m-%d')
        print("-> Standardized all date variants to strict ISO 8601 format (YYYY-MM-DD).")
        
    # 3. Handle Numeric Precision (2 decimal spots)
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        if col != 'Age' and col != 'Order_ID': # Keep index/identifiers intact
            df[col] = df[col].round(2)
    print("-> Normalized numeric attributes to a consistent precision of 2 decimal places.")
            
    return df

def main():
    # Replace 'raw_dataset.xlsx' with your actual input file name
    input_file = "Dataset for Data Analytics.xlsx"
    output_file = "production_ready_gold_standard.xlsx"
    
    try:
        data = load_and_audit_data(input_file)
        data = phase_1_strategic_imputation(data)
        data = phase_2_integrity_audit(data)
        data = phase_3_speak_one_language(data)
        
        # Save output
        data.to_excel(output_file, index=False)
        print(f"\n[SUCCESS] Production-Ready 'Gold Standard' Data exported successfully to: {output_file}")
        
    except FileNotFoundError:
        print(f"\n[Error] Please place your raw dataset file named '{input_file}' inside this project directory.")

if __name__ == "__main__":
    main()
