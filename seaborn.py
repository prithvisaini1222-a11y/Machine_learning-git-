
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    "Hours": [1, 2, 3, 4, 5],
    "Marks": [20, 30, 50, 70, 90]
}

sns.scatterplot(data=data, x="Hours", y="Marks")

plt.title("Study Hours vs Marks")
plt.show()
