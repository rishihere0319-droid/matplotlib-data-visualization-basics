import numpy as np
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales_2023 = [150, 200, 250, 300, 280, 350]
sales_2024 = [180, 220, 270, 320, 300, 400]

plt.figure(figsize=(8, 5))

plt.plot(months, sales_2023, color="blue", linestyle="--", marker="o", label="2023")
plt.plot(months, sales_2024, color="green", linestyle="-", marker="s", label="2024")

plt.title("Monthly Sales Comparison (2023 vs 2024)")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.legend()

max_idx = np.argmax(sales_2024)
max_month = months[max_idx]
max_sale = sales_2024[max_idx]

plt.annotate(
    f"Peak 2024 ({max_sale})",
    xy=(max_month, max_sale),
    xytext=(max_idx - 0.8, max_sale + 10),
    arrowprops=dict(facecolor="black", shrink=0.05, width=1, headwidth=6),
    fontsize=10,
    color="darkgreen"
)

plt.tight_layout()
plt.savefig("sales_comparison.png")
plt.show()
