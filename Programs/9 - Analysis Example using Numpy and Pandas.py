"""
Analysis of Salaries Data ( Hand On Activity )

1. Which Male and Female Professor has the highest and the lowest salaries
2. Which Professor takes the highest and lowest salaries.
3. Missing Salaries - should be mean of the matching salaries of those 
   whose service is the same
4. Missing phd - should be mean of the matching service 
5. How many are Male Staff and how many are Female Staff. 
   Show both in numbers and Graphically using Pie Chart.  
   Show both numbers and in percentage
6. How many are Prof, AssocProf and AsstProf. 
   Show both in numbers adn Graphically using a Pie Chart
7. Who are the senior and junior most employees in the organization.
8. Draw a histogram of the salaries divided into bin starting 
   from 50K and increment of 15K
"""


# --------------------------------------
# Analysis of Salaries Data (Hand-On Activity)
# --------------------------------------

# Importing required libraries
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------------
# Loading the dataset
# --------------------------------------
data = pd.read_csv("0 - Salaries.csv")

# --------------------------------------
# 1. Which Male and Female Professor has the highest and the lowest salaries
# --------------------------------------
male_professor = data[(data['sex'] == 'Male') & (data['rank'] == 'Prof')].sort_values('salary')
female_professor = data[(data['sex'] == 'Female') & (data['rank'] == 'Prof')].sort_values('salary')

print("\nMale Professor with Highest Salary:")
print(male_professor.iloc[-1])

print("\nMale Professor with Lowest Salary:")
print(male_professor.iloc[0])

print("\nFemale Professor with Highest Salary:")
print(female_professor.iloc[-1])

print("\nFemale Professor with Lowest Salary:")
print(female_professor.iloc[0])

# Handled Nan

male_professor = data[(data['sex'] == 'Male') & (data['rank'] == 'Prof') & (data['salary'].notna())].sort_values('salary')
female_professor = data[(data['sex'] == 'Female') & (data['rank'] == 'Prof') & (data['salary'].notna())].sort_values('salary')

print("\nMale Professor with Highest Salary (excluding NaNs):")
print(male_professor.iloc[-1])

print("\nMale Professor with Lowest Salary (excluding NaNs):")
print(male_professor.iloc[0])

print("\nFemale Professor with Highest Salary (excluding NaNs):")
print(female_professor.iloc[-1])

print("\nFemale Professor with Lowest Salary (excluding NaNs):")
print(female_professor.iloc[0])

# Particular values 

# Filter out NaN salaries
male_professor = data[(data['sex'] == 'Male') & (data['rank'] == 'Prof') & (data['salary'].notna())]
female_professor = data[(data['sex'] == 'Female') & (data['rank'] == 'Prof') & (data['salary'].notna())]

# Display salary and index only
print("\nMale Professor with Highest Salary:")
print(male_professor['salary'].idxmax(), male_professor['salary'].max())

print("\nMale Professor with Lowest Salary:")
print(male_professor['salary'].idxmin(), male_professor['salary'].min())

print("\nFemale Professor with Highest Salary:")
print(female_professor['salary'].idxmax(), female_professor['salary'].max())

print("\nFemale Professor with Lowest Salary:")
print(female_professor['salary'].idxmin(), female_professor['salary'].min())


# --------------------------------------
# 2. Which Professor takes the highest and lowest salaries
# --------------------------------------
prof_data = data[data['rank'] == 'Prof'].sort_values('salary')

print("\nProfessor with Highest Salary:")
print(prof_data.iloc[-1])

print("\nProfessor with Lowest Salary:")
print(prof_data.iloc[0])

# includes Nan

# Filter out NaN values
prof_data = data[data['rank'] == 'Prof'].sort_values('salary')
prof_data = prof_data[prof_data['salary'].notna()]  # Exclude NaNs

print("\nProfessor with Highest Salary (excluding NaNs):")
print(prof_data.iloc[-1])

print("\nProfessor with Lowest Salary (excluding NaNs):")
print(prof_data.iloc[0])

# sepcific details 

# Filter out NaN salaries
prof_data = data[(data['rank'] == 'Prof') & (data['salary'].notna())]

# Display salary and index only
print("\nProfessor with Highest Salary:")
print(prof_data['salary'].idxmax(), prof_data['salary'].max())

print("\nProfessor with Lowest Salary:")
print(prof_data['salary'].idxmin(), prof_data['salary'].min())

# --------------------------------------
# 3. Fill Missing Salaries with Mean of Matching Service (One-Line)
# --------------------------------------

# Count NaN values before filling
print("\nNumber of NaN salaries before filling:", data['salary'].isna().sum())

# One-line code to fill missing salaries with mean of matching service
data['salary'] = data.groupby('service')['salary'].transform(lambda x: x.fillna(x.mean()))

# Count NaN values after filling
print("\nNumber of NaN salaries after filling:", data['salary'].isna().sum())

# --------------------------------------
# 3. Fill Missing Salaries with Mean of Matching Discipline (Alternative Code)
# --------------------------------------

# adding data again 
data = pd.read_csv("0 - Salaries.csv")

# Count NaN values before filling
print("\nNumber of NaN Salaries before filling:", data['salary'].isna().sum())

# Calculate the mean salary for each discipline
a = data['salary'][data['discipline'] == 'A'].mean()
b = data['salary'][data['discipline'] == 'B'].mean()

# Fill missing salaries with the mean of matching discipline
data.loc[data['discipline'] == 'A', 'salary'] = data['salary'].fillna(a)
data.loc[data['discipline'] == 'B', 'salary'] = data['salary'].fillna(b)

# Count NaN values after filling
print("\nNumber of NaN Salaries after filling:", data['salary'].isna().sum())

# --------------------------------------
# 4. Fill Missing PhD with Mean of Matching Service (One-Line)
# --------------------------------------

# Count NaN values before filling
print("\nNumber of NaN PhD values before filling:", data['phd'].isna().sum())

# One-line code to fill missing PhD with mean of matching service (rounded)
data['phd'] = data.groupby('service')['phd'].transform(lambda x: x.fillna(round(x.mean())))

# Count NaN values after filling
print("\nNumber of NaN PhD values after filling:", data['phd'].isna().sum())

# --------------------------------------
# 4. Fill Missing PhD with Mean of Matching Discipline (Alternative Code)
# --------------------------------------

# adding data again 
data = pd.read_csv("0 - Salaries.csv")

# Count NaN values before filling
print("\nNumber of NaN PhD values before filling:", data['phd'].isna().sum())

# Calculate the mean PhD values for each discipline
a = data['phd'][data['discipline'] == 'A'].mean()
b = data['phd'][data['discipline'] == 'B'].mean()

# Fill missing PhD values with the mean of matching discipline
data.loc[data['discipline'] == 'A', 'phd'] = data['phd'].fillna(a)
data.loc[data['discipline'] == 'B', 'phd'] = data['phd'].fillna(b)

# Count NaN values after filling
print("\nNumber of NaN PhD values after filling:", data['phd'].isna().sum())

# --------------------------------------
# 5. Count Male and Female Staff with Pie Chart
# --------------------------------------
gender_count = data['sex'].value_counts()
gender_labels = gender_count.index
gender_values = gender_count.values

plt.figure(figsize=(7, 7))
plt.pie(gender_values, labels=gender_labels, autopct="%1.1f%%", startangle=140)
plt.title('Male vs Female Staff Distribution')
plt.axis('equal')
plt.show()

print("\nNumber of Male Staff:", gender_count['Male'])
print("Number of Female Staff:", gender_count['Female'])

# --------------------------------------
# 6. Count Prof, AssocProf, and AsstProf with Pie Chart
# --------------------------------------
rank_count = data['rank'].value_counts()
rank_labels = rank_count.index
rank_values = rank_count.values

plt.figure(figsize=(7, 7))
plt.pie(rank_values, labels=rank_labels, autopct="%1.1f%%", startangle=140)
plt.title('Rank Distribution')
plt.axis('equal')
plt.show()

# --------------------------------------
# 7. Senior and Junior Most Employees
# --------------------------------------
senior_most = data[data['service'] == data['service'].max()]
junior_most = data[data['service'] == data['service'].min()]

print("\nSenior Most Employee(s):")
print(senior_most)

print("\nJunior Most Employee(s):")
print(junior_most)

# --------------------------------------
# 8. Salary Histogram
# --------------------------------------
plt.figure(figsize=(10, 6))
plt.hist(data['salary'].dropna(), bins=range(50000, 190000, 15000), color='skyblue', edgecolor='black')
plt.xlabel('Salary')
plt.ylabel('Frequency')
plt.title('Salary Distribution')
plt.grid(True)
plt.show()

