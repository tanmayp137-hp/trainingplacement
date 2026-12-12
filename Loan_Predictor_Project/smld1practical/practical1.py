import pandas as pd
df = pd.read_csv(r"c:\Users\tanma\Downloads\student_data.csv")

print(df.head())
# find mean of age
print("Mean age",df["age"].mean())
print("Median age" , df["age"].median())
print("Mode age" , df["age"].mode()[0])
#histogram 
import matplotlib.pyplot as plt
plt.hist(df["age"], bins =6 , edgecolor = "black", )
plt.title("Histogram of student age")
plt.xlabel("Age")
plt.ylabel("Frequency")

mean_age = df["age"].mean()
median_age = df["age"].median()
mode_age  = df["age"].mode()

print("Mean Age:", mean_age)
print("Median Age:", median_age)
print("Mode Age:", mode_age)

plt.axvline(mean_age, color="red", linestyle= "--", linewidth=2, 
            label=f"Mean = {mean_age:.2f}")
plt.axvline(median_age, color="green", linestyle= "-", linewidth=2,
            label=f"Median = {median_age:.2f}")
plt.axvline(mode_age[0], color="purple", linestyle=":", linewidth=2,
            label=f"Mode = {mode_age [0]}")

plt.legend()



plt.show()