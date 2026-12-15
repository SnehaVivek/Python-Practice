# Line graphs using matplotlib practice notes

# Import the libraries
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Background color of the graphs 
plt.style.use('dark_background')

# Linear dataset for the line graph
rollno = [1,2,3,4,5,6,7]
marks=[10,20,30,40,50,60,70]

# Graphs the line plot
plt.plot(rollno,marks,'r-')
plt.show()

# Line style examples dot, dash etc
plt.plot(rollno,marks, linestyle='-')

# Color of the line 
plt.plot(rollno,marks,linestyle='--',color='#728569')
plt.show()

# Multiple plots on same figure
study_hours =[2,3,4,5,6,7,8]
marks =[10,39,57,89,46,37,89]

# Size of the graph
plt.figure(figsize=(8,8))
plt.xticks(np.arange(0,15,1))
plt.yticks(np.arange(0,100,5))

# Graph for mutliple plots
plt.plot(study_hours,marks,'r-')
plt.plot(rollno,marks,'r-', color='#728569')

# Label of the axis
plt.xlabel('Study hours')
plt.ylabel('Marks')
plt.show()

# Sales Dataset
data = {
    "Month": [
        "Jan", "Feb", "Mar", "Apr",
        "May", "Jun", "Jul", "Aug",
        "Sep", "Oct", "Nov", "Dec"
    ],

    "Sales": [
        45000, 52000, 48000, 65000,
        72000, 85000, 78000, 90000,
        95000, 105000, 115000, 130000
    ],

    "Profit": [
        8000, 10000, 9000, 12000,
        15000, 18000, 16000, 20000,
        22000, 25000, 28000, 35000
    ],

    "Marketing_Spend": [
        5000, 7000, 6000, 9000,
        10000, 12000, 11000, 14000,
        15000, 17000, 19000, 22000
    ],

    "Customers": [
        120, 140, 130, 180,
        200, 230, 210, 250,
        270, 300, 330, 380
    ]
}

df = pd.DataFrame(data)
print(df)

# Ploting for dataset
x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 30, 40]
plt.figure(figsize=(8, 4))
plt.plot(x, y)
plt.title("My first chart")
plt.xlabel("X axis")
plt.ylabel("Y axis")
plt.show()

# Styles for the dataset
# makers = "o","s","^","D","x","+"
# Linestles = "--","-","."
plt.plot(
    df["Month"],
    df["Sales"],
    color="green",
    marker="o",
    linestyle="--",
    linewidth=2,
    markersize=7
)
# Grid is use to put the lines in the graphs
plt.grid(True)
plt.title("Line chart between month and sales")
plt.show()

# Two lines in one graph
plt.figure(figsize=(10, 5))
plt.plot(
    df["Month"],
    df["Sales"],
    color="blue",
    marker="o",
    label="Sales"
)
plt.plot(
    df["Month"],
    df["Profit"],
    color="green",
    marker="s",
    label="Profit"
)
plt.title("Monthly Sales vs Profit")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.legend()
plt.grid(True)
plt.show()