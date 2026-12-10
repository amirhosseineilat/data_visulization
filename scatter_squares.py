import matplotlib.pyplot as plt

plt.style.use("seaborn-v0_8-darkgrid")
fig, ax = plt.subplots()
ax.scatter(2,4,s=200)

#set chart title and label axes
ax.set_title("square numbers", fontsize=24)
ax.set_xlabel("value", fontsize=14)
ax.set_ylabel("square of values", fontsize=14)

#set size of tick labals
ax.tick_params(labelsize=14)


plt.show()
