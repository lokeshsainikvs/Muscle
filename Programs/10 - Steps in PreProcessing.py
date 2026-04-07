# --------------------------------------
# Import Libraries
# --------------------------------------
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, OneHotEncoder, MinMaxScaler, StandardScaler

# --------------------------------------
# Handling Missing Values (Numerical)
# --------------------------------------
print("\n# 1. Handling Missing Values (Numerical)")
# Sample Data
data_num = {
    'ID': [1, 2, 3, 4, 5],
    'Age': [25, np.nan, 35, 40, np.nan],
    'Salary': [50000, 60000, np.nan, 80000, 90000]
}
df_num = pd.DataFrame(data_num)
print("\nBefore Handling Missing Values:\n", df_num)

# Handling Missing Values
df_num['Age'].fillna(df_num['Age'].mean(), inplace=True)
df_num['Salary'].fillna(df_num['Salary'].median(), inplace=True)

print("\nAfter Handling Missing Values:\n", df_num)

# --------------------------------------
# Handling Missing Values (Categorical)
# --------------------------------------
print("\n# 2. Handling Missing Values (Categorical)")
# Sample Data
data_cat = {
    'ID': [1, 2, 3, 4, 5],
    'Gender': ['Male', 'Female', np.nan, 'Male', np.nan],
    'City': ['Delhi', np.nan, 'Mumbai', 'Delhi', 'Bangalore']
}
df_cat = pd.DataFrame(data_cat)
print("\nBefore Handling Missing Values:\n", df_cat)

# Handling Categorical Missing Values
df_cat['Gender'].fillna('Unknown', inplace=True)
df_cat['City'].fillna(df_cat['City'].mode()[0], inplace=True)

print("\nAfter Handling Missing Values:\n", df_cat)

# --------------------------------------
# Removing Duplicate Rows and Columns
# --------------------------------------
print("\n# 3. Removing Duplicate Rows and Columns")
# Sample Data
data_dup = {
    'ID': [1, 2, 2, 4, 5],
    'Name': ['Alice', 'Bob', 'Bob', 'Charlie', 'David'],
    'Salary': [50000, 60000, 60000, 70000, 80000],
    'Dept': ['HR', 'IT', 'IT', 'Finance', 'HR']
}
df_dup = pd.DataFrame(data_dup)

print("\nBefore Removing Duplicates:\n", df_dup)

# Remove Duplicate Rows
df_dup.drop_duplicates(inplace=True)

# Remove Duplicate Columns
df_dup = df_dup.loc[:, ~df_dup.columns.duplicated()]

print("\nAfter Removing Duplicates:\n", df_dup)

# --------------------------------------
# Removing Unwanted Characters
# --------------------------------------
print("\n# 4. Removing Unwanted Characters")
# Sample Data
data_chars = {
    'ID': [1, 2, 3],
    'Name': ['@Alice#', 'B*b', 'C@harlie'],
    'Phone': ['+91-98765-4321', '(123) 456-7890', '98765-4321']
}
df_chars = pd.DataFrame(data_chars)

print("\nBefore Removing Unwanted Characters:\n", df_chars)

# Removing Special Characters
df_chars['Name'] = df_chars['Name'].str.replace(r'[^a-zA-Z]', '', regex=True)
df_chars['Phone'] = df_chars['Phone'].str.replace(r'[^0-9]', '', regex=True)

print("\nAfter Removing Unwanted Characters:\n", df_chars)

# --------------------------------------
# Removing Null Values
# --------------------------------------
print("\n# 5. Removing Null Values")
# Sample Data
data_null = {
    'ID': [1, 2, 3, 4],
    'Score': [85, np.nan, 92, 88],
    'Grade': ['A', 'B', np.nan, 'A']
}
df_null = pd.DataFrame(data_null)

print("\nBefore Removing Null Values:\n", df_null)

# Remove Rows with Nulls
df_null_cleaned = df_null.dropna()

print("\nAfter Removing Null Values:\n", df_null_cleaned)

# --------------------------------------
# Label Encoding (For Categorical Variables)
# --------------------------------------
print("\n# 6. Label Encoding")
# Sample Data
data_label = {
    'ID': [1, 2, 3, 4],
    'Color': ['Red', 'Blue', 'Green', 'Blue']
}
df_label = pd.DataFrame(data_label)

print("\nBefore Label Encoding:\n", df_label)

# Applying Label Encoding
le = LabelEncoder()
df_label['Color_Encoded'] = le.fit_transform(df_label['Color'])

print("\nAfter Label Encoding:\n", df_label)

# --------------------------------------
# One-Hot Encoding
# --------------------------------------
print("\n# 7. One-Hot Encoding")
# Sample Data
data_ohe = {
    'ID': [1, 2, 3, 4],
    'Department': ['HR', 'IT', 'Finance', 'IT']
}
df_ohe = pd.DataFrame(data_ohe)

print("\nBefore One-Hot Encoding:\n", df_ohe)

# Applying One-Hot Encoding
df_ohe_encoded = pd.get_dummies(df_ohe, columns=['Department'])

print("\nAfter One-Hot Encoding:\n", df_ohe_encoded)

# --------------------------------------
# Normalization (Min-Max Scaling)
# --------------------------------------
print("\n# 8. Normalization (Min-Max Scaling)")
# Sample Data
data_norm = {
    'ID': [1, 2, 3, 4],
    'Income': [40000, 50000, 60000, 70000]
}
df_norm = pd.DataFrame(data_norm)

print("\nBefore Normalization:\n", df_norm)

# Min-Max Scaling
scaler = MinMaxScaler()
df_norm['Income_Scaled'] = scaler.fit_transform(df_norm[['Income']])

print("\nAfter Normalization:\n", df_norm)

# --------------------------------------
# Scaling (Standardization)
# --------------------------------------
print("\n# 9. Scaling (Standardization)")
# Sample Data
data_scale = {
    'ID': [1, 2, 3, 4],
    'Height': [160, 170, 180, 190],
    'Weight': [60, 70, 80, 90]
}
df_scale = pd.DataFrame(data_scale)

print("\nBefore Scaling:\n", df_scale)

# Standardization
scaler = StandardScaler()
df_scale[['Height', 'Weight']] = scaler.fit_transform(df_scale[['Height', 'Weight']])

print("\nAfter Scaling:\n", df_scale)
