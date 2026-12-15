# Seaborn Problem solving

# Import the seaborn library
import seaborn as sns
# Other libraries 
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Dataset for the ploting
roll=[1,2,3,4,5,6,7,8,9,10]
marks=[46,57,89,64,74,83,93,65,46,57]

# Converting to DataFrame
sample_df = pd.DataFrame({"Roll_no":roll,"Marks":marks})
sample_df.head()

# Ploting the Line graph
sns.lineplot(data =sample_df,x='Roll_no',y='Marks' )
plt.title('Student Marks')

# Hue = 'Department' is use to segrate the requirment
# Style = 'Department' is use to group the department
# Legend =False will allow to remove the legend colum from the chart
# Pallete = 'Blue' change the line graph color into blue shades
# Alpha = 0.5 for the transperancy of the chart 

# Ploting the Dist Plot
sns.displot(data=sample_df,x='Roll_no',y='Marks')
plt.title('student marks')
plt.show()

# Plotting the Scatter plot
sns.scatterplot(x='Roll_no',y='Marks',data=sample_df)
plt.title('Student marks scatter chart')
plt.show()

# Plotting the bar plot 
sns.barplot(x='Roll_no',y='Marks',data=sample_df)
plt.title('Student marks')
plt.show()

# Ploting the heatmaps
# Dataset for the heatmap
map=pd.read_csv(f'C:/Users/HP/Downloads/UpGrad Python Practice/Datasets/hr_data.csv')
print(map.head())
# Plotting the heatmaps using the dataset
map_load = map.pivot_table(
    index='department',
    columns='number_project',
    values='average_montly_hours',
    aggfunc='mean'
)
print(map.head())
sns.heatmap(map_load, annot=True, cmap='coolwarm', fmt='.1f')
plt.title('Average no. of hours spend for each project by deparments')
plt.show()

# Counting instead of group by 
#sns.countplot(data=df,x="Deaprtment")
#plt.show()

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

# 3.1 Basic count plot - Employee Count by Department
 # df["Department"].value_counts()
sns.countplot(data = df,x='Department')
plt.show()

# 3.2 Horizontal count plot
sns.countplot(data = df,y='Department')
plt.show()

# Mutiple bar chart
# Hue is for adding the 3rd category chart
sns.countplot(
    data=df,
    x="Department",
    hue="Gender"
)
plt.show()

# This is use to count the numbers
ax = sns.countplot(
    data=df,
    x="Department",
    color="steelblue"
)
# This is two write the labels of the data
#for container in ax.containers:
#   ax.bar_label(container)
#plt.title("Employee Count by Department")
#plt.show()

# Mean of the bar
sns.barplot(
    data=df,
    x="Department",
    y="Salary",
    estimator="mean" 
)
plt.show()

# Heat Map
np.random.seed(42)
n = 300
df = pd.DataFrame({
    "Customer_ID": range(101, 101 + n),
    "Age": np.random.randint(18, 65, n),
    "Monthly_Income": np.random.normal(
        60000, 15000, n
    ).round(2),
    "Website_Visits": np.random.randint(1, 30, n),
    "City": np.random.choice(
        ["Delhi", "Mumbai", "Hyderabad", "Pune"], n
    ),
    "Gender": np.random.choice(
        ["Male", "Female"], n
    ),
    "Membership": np.random.choice(
        ["Premium", "Regular"], n
    ),
    "Discount": np.random.randint(5, 40, n),
    "Rating": np.random.randint(1, 6, n)
})
# Create relationship between income, visits and purchase
df["Purchase_Amount"] = (
    df["Monthly_Income"] * 0.08
    + df["Website_Visits"] * 150
    + df["Discount"] * 40
    + np.random.normal(0, 1000, n)
).clip(500).round(2)
# Premium membership benefit
df.loc[
    df["Membership"] == "Premium",
    "Purchase_Amount"
] += 2000
# Create profit column
df["Profit"] = (
    df["Purchase_Amount"] * 0.25
    - df["Discount"] * 10
).round(2)
sns.set_theme(style="whitegrid")
print(df.head())
print(df.shape)
print(df.describe())
plt.show()

sns.heatmap(df.corr(numeric_only=True) , annot=True, cmap='coolwarm')
plt.show()
# sns.pairplot( df[cols], hue='Membership', kind='reg', diag_kind='kde', plot_kws={'line_kws': {'color': 'red'}} ) plt.show()

# New Dataset:
np.random.seed(42)
n = 200
df = pd.DataFrame({
    "Order_ID": range(1001, 1001 + n),
    "Category": np.random.choice(
        ["Electronics", "Clothing", "Furniture"], n
    ),
    "City": np.random.choice(
        ["Delhi", "Mumbai", "Hyderabad", "Pune"], n
    ),
    "Gender": np.random.choice(
        ["Male", "Female"], n
    ),
    "Age": np.random.randint(18, 65, n),
    "Quantity": np.random.randint(1, 10, n),
    "Unit_Price": np.random.randint(500, 5000, n),
    "Discount": np.random.randint(5, 35, n),
    "Rating": np.random.randint(1, 6, n),
    "Payment_Mode": np.random.choice(
        ["UPI", "Cash", "Card"], n
    )
})
df["Sales"] = (
    df["Quantity"] * df["Unit_Price"] *
    (1 - df["Discount"] / 100)
).round(2)
df["Profit"] = (
    df["Sales"] * 0.25 -
    df["Quantity"] * 100
).round(2)
print(df.head())