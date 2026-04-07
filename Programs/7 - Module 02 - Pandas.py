# --------------------------------------
# Import Python Libraries
# --------------------------------------
import pandas as pd                      # For data manipulation and analysis
import numpy as np                       # For numerical operations
import matplotlib.pyplot as plt          # For data visualization
import seaborn as sns                    # For advanced visualization















# --------------------------------------
# 1. Creating a Series in Pandas
# --------------------------------------

# Create an Empty Series
print("\n# 1. Empty Series")
s = pd.Series()
print("Type of s:", type(s))             # Display the type of the Series
print(s)                                  # Print the empty Series


# Create a Series from a Python List
print("\n# 2. Series from List")
thelist = ['sentence 1', 'sentence 2', 'sentence 3']
s = pd.Series(thelist)                    
print("Type of s:", type(s))             # Type should be Series
print(s)                                  # Print the Series with default indexes


# Create a Series from a NumPy Array
print("\n# 3. Series from NumPy Array")
data = np.array(['a', 'b', 'c', 'd'])
print("Type of data:", type(data))        # Display type of the NumPy array
s = pd.Series(data)
print("Type of s:", type(s))             # Display type of the Series
print(s)                                  # Print the Series with default index


# Create a Series with Custom Index
print("\n# 4. Series with Custom Index")
data = np.array(['a', 'b', 'c', 'd'])
s = pd.Series(data, index=[100, 101, 102, 103])  # Custom index
print(s)


# --------------------------------------
# 2. Accessing Data from Series
# --------------------------------------

# Create a Series with Custom Index
print("\n# 5. Accessing Data from Series")
s = pd.Series([1, 2, 3, 4, 5], index=['a', 'b', 'c', 'd', 'e'])
print(s)

# Retrieve the first element using positional index
print("\nFirst Element (Positional Index):", s[0])

# Retrieve the first three elements
print("\nFirst 3 Elements (Slicing):")
print(s[:3])

# Retrieve the last three elements
print("\nLast 3 Elements (Slicing):")
print(s[-3:])


# --------------------------------------
# 3. Creating DataFrames in Pandas
# --------------------------------------

# Create an Empty DataFrame
print("\n# 6. Empty DataFrame")
df = pd.DataFrame()
print(df)

# Create a DataFrame from a List
print("\n# 7. DataFrame from List")
data = [1, 2, 3, 4, 5]                   
df = pd.DataFrame(data, columns=['Values'])  # Assign column name
print(df)


# Create a DataFrame from a List of Lists
print("\n# 8. DataFrame from List of Lists")
data = [['Alex', 10], ['Bob', 12], ['Clarke', 13]]
df = pd.DataFrame(data, columns=['Name', 'Age'])  # Assigning column names
print(df)


# Create a DataFrame from Dictionary of Series
print("\n# 9. DataFrame from Dictionary of Series")
d = {
    'one': pd.Series([1, 2, 3], index=['a', 'b', 'c']),
    'two': pd.Series([1, 2, 3, 4], index=['a', 'b', 'c', 'd'])
}
df = pd.DataFrame(d)
print(df)


# --------------------------------------
# 4. Selecting Rows in DataFrames
# --------------------------------------

# Selecting Rows by Label (using .loc)
print("\n# 10. Row Selection by Label")
d = {
    'one': pd.Series([1, 2, 3], index=['a', 'b', 'c']),
    'two': pd.Series([1, 2, 3, 4], index=['a', 'b', 'c', 'd'])
}
df = pd.DataFrame(d)
print(df)

# Select row with label 'b'
print("\nSelecting row with label 'b':")
print(type(df.loc['b']))                  # Type is Series
print(df.loc['b'])


# Selecting Rows by Integer Location (using .iloc)
print("\n# 11. Row Selection by Integer Location")
print(df)

# Select row at index position 1
print("\nSelecting row at index 1:")
print(type(df.iloc[1]))                   # Type is Series
print(df.iloc[1])                         # Print the row at index 1















# --------------------------------------
# 1. Getting and Knowing Your Data
# --------------------------------------

print("\n# 1. Getting and Knowing Your Data")

# Loading a sample dataset
df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Age': [25, 30, 35, 40, 45],
    'Salary': [50000, 60000, 70000, 80000, 90000],
    'Gender': ['F', 'M', 'M', 'M', 'F']
})

# Display basic information
print("\nData Overview:")
print(df.info())               # Information about the dataset
print("\nFirst 3 Rows:")
print(df.head(3))              # Display first 3 rows
print("\nSummary Statistics:")
print(df.describe())           # Summary stats for numerical columns
print("\nColumns and Data Types:")
print(df.dtypes)               # Data types of each column

# --------------------------------------
# 2. Filtering and Sorting
# --------------------------------------

print("\n# 2. Filtering and Sorting")

# Filtering
print("\nFilter: Age > 30")
filtered_df = df[df['Age'] > 30]    # Filter rows where age > 30
print(filtered_df)

# Sorting
print("\nSorting by Salary (Descending):")
sorted_df = df.sort_values('Salary', ascending=False)
print(sorted_df)

# Multiple Conditions
print("\nFilter by Multiple Conditions (Age > 30 and Gender = M):")
filtered_df = df[(df['Age'] > 30) & (df['Gender'] == 'M')]
print(filtered_df)

# --------------------------------------
# 3. Grouping
# --------------------------------------

print("\n# 3. Grouping")

# Group by Gender and calculate the mean salary
print("\nMean Salary by Gender:")
grouped_df = df.groupby('Gender')['Salary'].mean()
print(grouped_df)

# Multiple aggregations
print("\nMultiple Aggregations (Count and Mean Salary by Gender):")
agg_df = df.groupby('Gender').agg({'Salary': ['count', 'mean']})
print(agg_df)

# --------------------------------------
# 4. Apply
# --------------------------------------

print("\n# 4. Apply")

# Using `apply()` to create a new column with custom logic
def age_category(age):
    if age < 30:
        return 'Young'
    elif age < 40:
        return 'Middle-aged'
    else:
        return 'Senior'

df['Age_Group'] = df['Age'].apply(age_category)
print("\nNew Column with Age Categories:")
print(df)

# Applying a Lambda Function
df['Tax'] = df['Salary'].apply(lambda x: x * 0.1)
print("\nTax Column (10% of Salary):")
print(df)

# --------------------------------------
# 5. Merge
# --------------------------------------

print("\n# 5. Merge")

# Creating two DataFrames to merge
df1 = pd.DataFrame({'ID': [1, 2, 3], 'Name': ['Alice', 'Bob', 'Charlie'], 'Salary': [50000, 60000, 70000]})
df2 = pd.DataFrame({'ID': [1, 2, 4], 'Department': ['HR', 'IT', 'Finance']})

# Merging DataFrames on ID
print("\nInner Merge on ID:")
merged_df = pd.merge(df1, df2, how='inner', on='ID')
print(merged_df)

# Left Merge
print("\nLeft Merge:")
left_merge = pd.merge(df1, df2, how='left', on='ID')
print(left_merge)

# Right Merge
print("\nRight Merge:")
right_merge = pd.merge(df1, df2, how='right', on='ID')
print(right_merge)

# --------------------------------------
# 6. Stats
# --------------------------------------

print("\n# 6. Stats")

# Basic Statistical Operations
print("\nMean Salary:")
print(df['Salary'].mean())

print("\nStandard Deviation of Age:")
print(df['Age'].std())

# Value Counts
print("\nGender Value Counts:")
print(df['Gender'].value_counts())

# --------------------------------------
# 7. Creating Series and DataFrame
# --------------------------------------

print("\n# 8. Creating Series and DataFrame")

# Creating a Series
s = pd.Series([10, 20, 30, 40, 50])
print("\nSeries:")
print(s)

# Creating a DataFrame
df_new = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
print("\nDataFrame:")
print(df_new)

# --------------------------------------
# 8. Time Series
# --------------------------------------

print("\n# 9. Time Series")

# Creating a Time Series
date_rng = pd.date_range(start='2025-01-01', end='2025-01-10', freq='D')
time_series = pd.Series(np.random.randn(len(date_rng)), index=date_rng)
print("\nTime Series Data:")
print(time_series)

# Plotting Time Series
time_series.plot(title='Time Series Example')
plt.show()

# --------------------------------------
# 9. Deleting
# --------------------------------------

print("\n# 10. Deleting")

# Deleting a column
print("\nDelete 'Tax' Column:")
df.drop('Tax', axis=1, inplace=True)
print(df)

# Deleting rows
print("\nDelete First Row:")
df.drop(df.index[0], inplace=True)
print(df)

# --------------------------------------
# 10. Indexing
# --------------------------------------

print("\n# 11. Indexing")

# Set Index
print("\nSet 'Name' as Index:")
df.set_index('Name', inplace=True)
print(df)

# Reset Index
print("\nReset Index:")
df.reset_index(inplace=True)
print(df)

# --------------------------------------
# 11. Aggregation and Computation
# --------------------------------------

print("\n# 12. Aggregation and Computation")

# Sum, Mean, and Count
print("\nSum of Salary:")
print(df['Salary'].sum())

print("\nMean Age:")
print(df['Age'].mean())

print("\nCount of Gender:")
print(df['Gender'].value_counts())

# --------------------------------------
# Sample Dataset Creation
# --------------------------------------
# Creating a sample DataFrame with missing values and numerical data
data = {
    'ID': [1, 2, 3, 4, 5, 6],
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve', np.nan],
    'Age': [25, 30, 35, np.nan, 45, 50],
    'Salary': ['INR 50,000', 'INR 60,000', np.nan, 'INR 80,000', 'INR 90,000', 'INR 0'],
    'Gender': ['F', 'M', 'M', 'M', 'F', 'F'],
    'Service': [5, 8, np.nan, 12, 15, 4],
    'phd': [1, np.nan, 2, 3, np.nan, 4]
}

df = pd.DataFrame(data)
print("\n# Original DataFrame:")
print(df)


# --------------------------------------
# 12. Data Cleaning and Preprocessing
# --------------------------------------

# Removing INR symbol and converting Salary column to numeric
print("\n# Removing INR and Converting Salary to Numeric:")
df['Salary'] = df['Salary'].str.replace('INR', '').str.replace(',', '')
df['Salary'] = pd.to_numeric(df['Salary'], errors='coerce')
print(df)

# Converting Gender to binary (Male=0, Female=1)
print("\n# Adding 'bool_sex' Column (Male=0, Female=1):")
df['bool_sex'] = df['Gender'].map(lambda x: 0 if x == 'M' else 1)
print(df)


# --------------------------------------
# 13. DataFrame Sorting
# --------------------------------------

# Sorting by a single column (Service)
print("\n# Sorted by 'Service' (Ascending):")
df_sorted = df.sort_values(by='Service')
print(df_sorted)

# Sorting by Salary (Lowest and Highest)
print("\n# Employee with Lowest Salary:")
print(df.sort_values(by='Salary', ascending=True).head(1))

print("\n# Employee with Highest Salary:")
print(df.sort_values(by='Salary', ascending=False).head(1))

# Sorting by multiple columns
print("\n# Sorted by 'Service' (Ascending) and 'Salary' (Descending):")
df_sorted = df.sort_values(by=['Service', 'Salary'], ascending=[True, False])
print(df_sorted)


# --------------------------------------
# 14. Handling Missing Values
# --------------------------------------

# Checking for missing values
print("\n# Missing Values in Each Column:")
print(df.isnull().sum())

# Dropping rows with all NaN values
print("\n# Drop Rows with All NaN Values:")
df_no_all_nan = df.dropna(how='all')
print(df_no_all_nan)

# Dropping columns with all NaN values
print("\n# Drop Columns with All NaN Values:")
df_no_nan_columns = df.dropna(axis=1, how='all')
print(df_no_nan_columns)

# Dropping rows with fewer than 5 non-missing values
print("\n# Drop Rows with Less Than 5 Non-Missing Values:")
df_thresh = df.dropna(thresh=5)
print(df_thresh)

# Filling missing values with zeros
print("\n# Replace Missing Values with 0:")
df_fill_zeros = df.fillna(0)
print(df_fill_zeros)

# Identifying rows with missing values in specific columns
print("\n# Rows with Missing 'phd' Values:")
print(df[df['phd'].isnull()])

print("\n# Rows with Missing 'Salary' Values:")
print(df[df['Salary'].isnull()])

# Replacing zero values with NaN in Salary
print("\n# Replace Zero with NaN in 'Salary' Column:")
df['Salary'] = df['Salary'].replace(0, np.NaN)
print(df)

# Checking for any null values in columns
print("\n# Columns with Null Values:")
print(df.isnull().any(axis=0))

# Selecting rows with at least one missing value
print("\n# Rows with At Least One Missing Value:")
print(df[df.isnull().any(axis=1)])

# Removing records with missing values
print("\n# Remove Rows with Missing Values:")
new_df = df.dropna()
print(new_df)

# Filling missing values with Mean and Median
print("\n# Fill Missing 'phd' Values with Mean:")
df['phd'] = df['phd'].fillna(df['phd'].mean())
print(df)

print("\n# Fill Missing 'Salary' Values with Median:")
df['Salary'] = df['Salary'].fillna(df['Salary'].median())
print(df)


