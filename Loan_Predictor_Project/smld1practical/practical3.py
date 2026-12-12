import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\tanma\Downloads\college_student_management_data.csv")

# Select age column
age = df["age"]

# Before CLT
plt.hist(age, bins=10, edgecolor="black")
plt.title("Before CLT - Age")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()

# Apply CLT
sample_means = []

for i in range(30):
    sample = age.sample(30, random_state=i)
    sample_means.append(sample.mean())

# Print sample means
print("Sample Means:")
for mean in sample_means:
    print(mean)

# After CLT
plt.hist(sample_means, bins=10, edgecolor="black")
plt.title("After CLT - Distribution of Sample Means")
plt.xlabel("Sample Mean Age")
plt.ylabel("Frequency")
plt.show()