# Hist chart using matplotlib 


# Import the libraries 
import matplotlib.pyplot as plt
import numpy as np 
import pandas as pd
import seaborn as sns

# Background setup into dark
plt.style.use('dark_background')

# Dataset generate 
mark_50_students = np.random.randint(0,100,(50))
print(mark_50_students)
b = np.arange(0,100,5)

# Plot the histogram 
plt.hist(mark_50_students)
plt.show()

# Ploting with the figure size and axis size
plt.figure(figsize=(6,6))
plt.hist(mark_50_students,bins = b)
plt.xticks(np.arange(0,100,5))
plt.show()

# Change the color of the histogram
plt.hist(mark_50_students,bins=b,color='orange')
plt.xticks(np.arange(0,100,5))
plt.title('Marks of group of students')
plt.xlabel('Marks')
plt.ylabel('Number of students')
plt.show()

# Horizontal histogram chart
plt.hist(mark_50_students,color='red',orientation='horizontal')
plt.yticks(np.arange(0,100,5))
plt.show()

# Line histogram horizontal chart
plt.hist(mark_50_students,color='red',orientation='horizontal',histtype='step')
plt.yticks(np.arange(0,100,5))
plt.title('Horizontal marks distribution')
plt.xlabel('Number of students')
plt.ylabel('Marks')
plt.show()

# PLoting the graphs
np.random.seed(42)
n = 300
df = pd.DataFrame({

    "Employee_ID": range(101, 101 + n),

    "Department": np.random.choice(
        ["IT", "HR", "Finance", "Marketing"],
        size=n,
        p=[0.4, 0.2, 0.25, 0.15]
    ),

    "Gender": np.random.choice(
        ["Male", "Female"],
        size=n
    ),

    "Age": np.random.randint(22, 55, n),

    "Experience": np.random.randint(1, 20, n),

    "Salary": np.random.normal(
        60000, 12000, n
    ).round(2),

    "Performance": np.random.normal(
        75, 10, n
    ).clip(0, 100).round(2),

    "Employment_Type": np.random.choice(
        ["Full-Time", "Contract"],
        size=n,
        p=[0.8, 0.2]
    )
})

# Introduce department-specific salary differences
df.loc[df["Department"] == "IT", "Salary"] += 15000
df.loc[df["Department"] == "Finance", "Salary"] += 10000
df.loc[df["Department"] == "HR", "Salary"] -= 5000

# Introduce salary outliers
df.loc[0, "Salary"] = 250000
df.loc[1, "Salary"] = 300000
df.loc[2, "Salary"] = 15000
print(df.columns)
# Bins are numerical intervals into which observations are grouped.
sns.histplot(data=df, x="Salary", bins=5)
plt.show()
sns.histplot(data=df, x="Salary", bins=20)
plt.show()
sns.histplot(data=df, x="Salary", bins=50)
plt.show()

# Box ploting
sns.boxplot(
    data=df,
    y="Salary"
)
plt.title("Employee Salary Distribution")
plt.show()
