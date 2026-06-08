# ==========================================
# HR DATA VISUALIZATION DASHBOARD
# MULTI-COLOR VIRIDIS THEME
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load Dataset
df = pd.read_csv("10_hr_event_data.csv")

# Data Cleaning
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["Experience_Yrs"] = pd.to_numeric(df["Experience_Yrs"], errors="coerce")
df["Monthly_Salary_INR"] = pd.to_numeric(df["Monthly_Salary_INR"], errors="coerce")
df["Job_Satisfaction"] = pd.to_numeric(df["Job_Satisfaction"], errors="coerce")

# Viridis Color Palette
cmap = plt.cm.viridis

# Create Dashboard
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# --------------------------------
# 1. Department Distribution
# --------------------------------
dept = df["Department"].value_counts()
colors1 = cmap(np.linspace(0, 1, len(dept)))

axes[0,0].bar(dept.index, dept.values, color=colors1)
axes[0,0].set_title("Employee Distribution by Department")

for i, v in enumerate(dept.values):
    axes[0,0].text(i, v, str(v), ha="center")

# --------------------------------
# 2. Performance Level
# --------------------------------
perf = df["Performance_Level"].value_counts()
colors2 = cmap(np.linspace(0, 1, len(perf)))

axes[0,1].pie(
    perf.values,
    labels=perf.index,
    autopct="%1.1f%%",
    colors=colors2
)
axes[0,1].set_title("Performance Level Analysis")

# --------------------------------
# 3. Attrition Analysis
# --------------------------------
attr = df["Attrition"].fillna("Unknown").value_counts()
colors3 = cmap(np.linspace(0, 1, len(attr)))

axes[1,0].bar(attr.index, attr.values, color=colors3)

for i, v in enumerate(attr.values):
    axes[1,0].text(i, v, str(v), ha="center")

axes[1,0].set_title("Employee Attrition")

# --------------------------------
# 4. Salary Distribution
# --------------------------------
axes[1,1].hist(
    df["Monthly_Salary_INR"].dropna(),
    bins=10,
    color=cmap(0.7),
    edgecolor="black"
)

axes[1,1].set_title("Salary Distribution")
axes[1,1].set_xlabel("Salary (INR)")
axes[1,1].set_ylabel("Employees")

# --------------------------------
# Dashboard Title
# --------------------------------
plt.suptitle(
    "HR Analytics Dashboard",
    fontsize=18,
    fontweight="bold"
)

plt.tight_layout()
plt.show()
