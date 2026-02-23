import matplotlib.pyplot as plt

# Sample data
data = [12, 15, 14, 10, 18, 20, 22, 19, 17]

# Create small box plot
plt.figure(figsize=(3, 3))   # small plot size
plt.boxplot(data)

plt.title("Sample Box Plot")
plt.show()