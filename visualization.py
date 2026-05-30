import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("dataset", sep="\t")

# Department-wise patients
df['department'].value_counts().plot(kind='bar')

plt.title("Patients by Department")
plt.xlabel("Department")
plt.ylabel("Number of Patients")

plt.show()