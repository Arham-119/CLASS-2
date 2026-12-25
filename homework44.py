import matplotlib.pyplot as plt
import numpy as np

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
income = np.array([3200, 3400, 3100, 3600, 3500, 3800])
expenses = np.array([2500, 2900, 3300, 2800, 3650, 3100])

net_cashflow = income - expenses
cumulative_savings = np.cumsum(net_cashflow)

housing = np.array([1200, 1200, 1200, 1200, 1200, 1200])
food = np.array([650, 700, 750, 680, 800, 700])
transport = np.array([400, 500, 650, 470, 950, 600])
utilities = np.array([250, 500, 700, 450, 700, 600])

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Income, Expenses, and Savings Overview", fontsize=16, fontweight="bold")

ax1 = axes[0, 0]
ax1.plot(months, income, marker="o", linewidth=2, label="Income")
ax1.plot(months, expenses, marker="s", linewidth=2, label="Expenses")
ax1.set_title("Monthly Income vs. Expenses")
ax1.set_xlabel("Month")
ax1.set_ylabel("Amount ($)")
ax1.legend()
ax1.grid(True, linestyle="--", alpha=0.5)

ax2 = axes[0, 1]
colors = ["green" if val >= 0 else "red" for val in net_cashflow]
ax2.bar(months, net_cashflow, color=colors)
ax2.axhline(0, color="black", linewidth=1)
ax2.set_title("Monthly Net Cash Flow")
ax2.set_xlabel("Month")
ax2.set_ylabel("Net ($)")
ax2.grid(True, axis="y", linestyle="--", alpha=0.5)

ax3 = axes[1, 0]
x = np.arange(len(months))
width = 0.2
ax3.bar(x - 1.5 * width, housing, width, label="Housing")
ax3.bar(x - 0.5 * width, food, width, label="Food")
ax3.bar(x + 0.5 * width, transport, width, label="Transport")
ax3.bar(x + 1.5 * width, utilities, width, label="Utilities")
ax3.set_title("Expense Categories")
ax3.set_xlabel("Month")
ax3.set_ylabel("Expense ($)")
ax3.set_xticks(x)
ax3.set_xticklabels(months)
ax3.legend()
ax3.grid(True, axis="y", linestyle="--", alpha=0.5)

ax4 = axes[1, 1]
ax4.plot(months, cumulative_savings, marker="o", linewidth=2, color="navy")
ax4.fill_between(months, cumulative_savings, 0, where=(cumulative_savings >= 0), interpolate=True, color="green", alpha=0.25)
ax4.fill_between(months, cumulative_savings, 0, where=(cumulative_savings <= 0), interpolate=True, color="red", alpha=0.25)
ax4.axhline(0, color="black", linewidth=1)
ax4.set_title("Cumulative Savings")
ax4.set_xlabel("Month")
ax4.set_ylabel("Savings ($)")
ax4.grid(True, linestyle="--", alpha=0.5)

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig("dashboard.png", dpi=300)