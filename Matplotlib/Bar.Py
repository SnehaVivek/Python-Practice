# Bar Graphs using Matplotblib

# Import the libraries 
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Some basics for the graphs background:
#sns.set_style("darkgrid")
#sns.set_style("white")
#sns.set_style("dark")
#sns.set_style("ticks")

# Dataset for the bar graphs
subjects=['Maths','English','Science','Computers']
marks=[89,90,67,99]
marks2=[67,89,90,78]


# Vertical bar chart

# Plot the bar graphs 
plt.bar(subjects,marks)
plt.show()

# Change the color of the bars in the graphs
plt.bar(subjects,marks,color='green')
colour=['blue','green','red','yellow']
plt.bar(subjects,marks,color=colour)        # For mutilpe colors of the bar

# Width of the bar graphs
plt.bar(subjects,marks,width=0.3)

# Provide borders to the bars 
plt.bar(subjects,marks,edgecolor='white')

# Provide the border line width
plt.bar(subjects,marks,edgecolor='white',linewidth=3)


# Horizontal bar chart

# Ploting the horizontal bar chart
plt.figure(figsize=(8,8))
plt.xticks(np.arange(0,100,5))
plt.barh(subjects,marks,color=colour)
plt.xlabel('Marks')
plt.ylabel('Subjects')

# Mutiple chats in one
plt.figure(figsize=(6,6))
plt.xticks(np.arange(0,100,5))

# To avoid overlap of two bar charts 
subject_len=np.arange(len(subjects))
w=0.4

# Ploting the graphs without overlapping
plt.barh(subject_len,marks,color='red',height=0.4)       # For vertical it will be width
plt.barh(subject_len+w,marks2,color='blue',height=0.4)   # For horizontal it will be height
plt.xlabel('Marks')
plt.ylabel('Subjects')
plt.show()

# Dataset Sales 
product_df = pd.DataFrame({
    "Product": [
        "Laptop", "Mobile", "Tablet",
        "Headphone", "Monitor"
    ],

    "Sales": [
        250000, 180000, 120000,
        80000, 150000
    ],

    "Profit": [
        50000, 35000, 25000,
        15000, 30000
    ],

    "Target": [
        230000, 200000, 100000,
        90000, 140000
    ]
})

# Bar chart for the sales dataset
plt.bar(product_df['Product'],product_df['Sales'])
plt.show()

# Bar chart more polish
plt.figure(figsize=(9, 5))
plt.bar(
    product_df["Product"],
    product_df["Sales"],
    color="skyblue",
    edgecolor="black",
    width=0.6,
    alpha=0.8
)
plt.title("Product-wise Sales", fontsize=16)
plt.xlabel("Product")
plt.ylabel("Sales")
plt.show()

# Horizontal Graph
sorted_df = product_df.sort_values("Sales")
plt.barh(
    sorted_df["Product"],
    sorted_df["Sales"],
    color="orange"
)
plt.title("Product Sales Ranking")
plt.xlabel("Sales")
plt.ylabel("Product")
plt.show()

