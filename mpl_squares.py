import matplotlib.pyplot as plt

squares= [number ** 2 for number in range(1,100000)]

fig, ax = plt.subplots()
ax.plot(squares)

plt.show()
