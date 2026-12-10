import matplotlib.pyplot as plt

input_values = [number for number in range(1,10)]
squares= [number ** 2 for number in range(1,10)]

plt.style.use("seaborn-v0_8-darkgrid")

fig, ax = plt.subplots()
ax.plot(input_values,squares, linewidth=3)

# set chart title and labal axes
ax.set_title("square numbers", fontsize=24)
ax.set_xlabel("value", fontsize=14)
ax.set_ylabel("square of values", fontsize=14)

#set size of tick labals
ax.tick_params(labelsize=14)

plt.show()
