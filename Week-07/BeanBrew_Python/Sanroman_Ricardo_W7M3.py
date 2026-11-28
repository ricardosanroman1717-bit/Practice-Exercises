# Bean & Brew - Week 7, Module 3
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os

print('Matplotlib is ready!')

# Task 1.1: Your first line graph
xpoints = np.array([1, 7])
ypoints = np.array([2, 14])
plt.plot(xpoints, ypoints)
plt.title('Cold Brew Trial')
plt.xlabel('Day')
plt.ylabel('Cups Sold')
plt.show()
daily_cups = np.array([112, 98, 105, 120, 138, 162, 151])
# Prediction: without x values, the days are numbered 0 through 6.
plt.plot(daily_cups)
plt.title('Daily Cups Sold')
plt.xlabel('Day Index')
plt.ylabel('Cups Sold')
plt.show()

# Task 1.2: Plot data from a DataFrame
monthly = pd.DataFrame({
    'month': [1, 2, 3, 4, 5, 6],
    'cups_sold': [3120, 2890, 3410, 3655, 3980, 4210]
})
plt.title('Cups Sold, January to June')
plt.xlabel('Month')
plt.ylabel('Cups Sold')
plt.plot(monthly['month'], monthly['cups_sold'])
plt.show()

# Task 1.3: Plot markers
plt.plot(monthly['month'], monthly['cups_sold'], marker='o')
plt.title('Monthly Cups Sold with Markers')
plt.xlabel('Month')
plt.ylabel('Cups Sold')
plt.show()
plt.plot(monthly['month'], monthly['cups_sold'], 'o')
plt.title('Monthly Cups Sold: Points Only')
plt.xlabel('Month')
plt.ylabel('Cups Sold')
plt.show()

# Task 1.4: Style the markers
plt.plot(monthly['month'], monthly['cups_sold'], marker='D', ms=10, mfc='gold', mec='saddlebrown')
plt.title('Monthly Cups Sold: Diamonds')
plt.xlabel('Month')
plt.ylabel('Cups Sold')
plt.show()
plt.plot(monthly['month'], monthly['cups_sold'], marker='*', color='purple')
plt.title('Monthly Cups Sold: Stars')
plt.xlabel('Month')
plt.ylabel('Cups Sold')
plt.show()
plt.plot(monthly['month'], monthly['cups_sold'], marker='s', color='green')
plt.title('Monthly Cups Sold: Squares')
plt.xlabel('Month')
plt.ylabel('Cups Sold')
plt.show()
plt.plot(monthly['month'], monthly['cups_sold'], marker='D', ms=10, mfc='gold', mec='saddlebrown')
plt.title('Monthly Cups Sold')
plt.xlabel('Month')
plt.ylabel('Cups Sold')
plt.show()

# Task 1.5: Predict, then run: fmt shortcut
plt.plot(monthly['month'], monthly['cups_sold'], 's--g')
plt.title('Monthly Cups Sold: Green Squares')
plt.xlabel('Month')
plt.ylabel('Cups Sold')
plt.show()
# Prediction: 'o:brown' raises a ValueError because the format string contains two color symbols.
# plt.plot(monthly['month'], monthly['cups_sold'], 'o:brown')  # ValueError: invalid format string (two color symbols).
plt.plot(monthly['month'], monthly['cups_sold'], 'o:', color='brown')
plt.title('Monthly Cups Sold: Brown Circles')
plt.xlabel('Month')
plt.ylabel('Cups Sold')
plt.show()

# Task 1.6: Style the lines
back_bay = np.array([1050, 960, 1120, 1190, 1280, 1330])
seaport = np.array([1010, 940, 1150, 1240, 1370, 1480])
plt.plot(monthly['month'], back_bay, lw=4, c='seagreen', label='Back Bay')
plt.plot(monthly['month'], seaport, ls='--', marker='o', c='#D98E1F', label='Seaport')
plt.title('Cups Sold: Back Bay vs Seaport')
plt.xlabel('Month')
plt.ylabel('Cups Sold')
plt.legend()
plt.show()

# Task 1.7: Set the figure size
print(plt.rcParams['figure.figsize'])
kendall = np.array([1060, 990, 1140, 1225, 1330, 1400])
plt.figure(figsize=(10, 4))
plt.plot(monthly['month'], back_bay, lw=4, c='seagreen', label='Back Bay')
plt.plot(monthly['month'], seaport, ls='--', marker='o', c='#D98E1F', label='Seaport')
plt.plot(monthly['month'], kendall, c='steelblue', label='Kendall Square')
plt.title('Cups Sold by Store')
plt.xlabel('Month')
plt.ylabel('Cups Sold')
plt.legend()
plt.show()

# Task 2.1: Labels, fonts and a legend
font1 = {'color': 'darkblue', 'size': 15}
font2 = {'family': 'serif'}
plt.title('Cups Sold by Store', fontdict=font1, loc='left')
plt.xlabel('Month', fontdict=font2)
plt.ylabel('Cups Sold', fontdict=font2)
plt.plot(monthly['month'], back_bay, lw=4, c='seagreen', label='Back Bay')
plt.plot(monthly['month'], seaport, ls='--', marker='o', c='#D98E1F', label='Seaport')
plt.plot(monthly['month'], kendall, c='steelblue', label='Kendall Square')
plt.legend()
plt.show()

# Task 2.2: Add a grid
plt.title('Total Cups Sold per Month')
plt.xlabel('Month')
plt.ylabel('Cups Sold')
plt.plot(monthly['month'], monthly['cups_sold'], marker='o')
plt.grid(color='gray', linestyle='--', linewidth=0.5)
plt.show()
plt.title('Total Cups Sold per Month')
plt.xlabel('Month')
plt.ylabel('Cups Sold')
plt.plot(monthly['month'], monthly['cups_sold'], marker='o')
plt.grid(axis='y', color='gray', linestyle='--', linewidth=0.5)
plt.show()

# Task 2.3: Predict, then run: bar charts
store_rev = pd.DataFrame({
    'store': ['Back Bay', 'Kendall Square', 'Seaport'],
    'revenue': [38.75, 39.00, 60.25]
})
plt.title('Online Revenue by Store, Q1 ($)')
plt.xlabel('Store')
plt.ylabel('Revenue ($)')
plt.bar(store_rev['store'], store_rev['revenue'], color='mediumpurple', width=0.6)
plt.show()
drinks = ['Chai', 'Cold Brew', 'Espresso', 'Latte', 'Mocha']
# Prediction: five drink labels and four values cause a ValueError about mismatched shapes.
# plt.barh(drinks, [4, 6, 2, 12])  # ValueError: shape mismatch between (5,) and (4,).
cups = [4, 6, 2, 12, 6]
plt.title('Online Cups Sold by Drink, Q1')
plt.xlabel('Cups Sold')
plt.ylabel('Drink')
plt.barh(drinks, cups, color='seagreen', height=0.5)
plt.show()

# Task 2.4: Scatter chart
# Cold brew increases on hotter days, while latte sales decrease.
temps = np.array([48, 52, 55, 61, 64, 68, 72, 75, 79, 84])
cold_brew = np.array([22, 25, 31, 38, 41, 50, 57, 60, 68, 74])
latte = np.array([88, 84, 80, 74, 70, 66, 61, 55, 52, 47])
plt.scatter(temps, cold_brew, c='teal', label='Cold Brew')
plt.scatter(temps, latte, c='chocolate', label='Latte')
plt.title('Daily Cups Sold vs Temperature')
plt.xlabel('Temperature (°F)')
plt.ylabel('Cups Sold')
plt.legend()
plt.show()

# Task 2.5: Colour the dots with a colour map
busy = np.array([35, 40, 38, 52, 55, 61, 70, 78, 86, 95])
plt.scatter(temps, cold_brew, c=busy, cmap='plasma')
plt.colorbar()
plt.title('Cold Brew vs Temperature (colour = % seats taken)')
plt.xlabel('Temperature (°F)')
plt.ylabel('Cold Brew Cups')
plt.show()
plt.scatter(temps, cold_brew, c=busy, cmap='viridis')
plt.colorbar()
plt.title('Cold Brew vs Temperature (colour = % seats taken)')
plt.xlabel('Temperature (°F)')
plt.ylabel('Cold Brew Cups')
plt.show()

# Task 2.6: Histogram of wait times
np.random.seed(7)
waits = np.random.normal(loc=4, scale=1, size=1000)
print(np.round(np.mean(waits), 2))
for bins in [5, 60, 15]:
    plt.figure(figsize=(10, 6))
    plt.hist(waits, bins=bins, color='skyblue', edgecolor='black')
    plt.title('Wait Times for 1,000 Simulated Orders')
    plt.xlabel('Wait (minutes)')
    plt.ylabel('Number of Orders')
    plt.grid(axis='y', alpha=0.75)
    plt.show()

# Task 2.7: Pie chart of drink sales
explode = [0, 0, 0, 0.1, 0]
plt.figure(figsize=(8, 5))
plt.pie(cups, startangle=90, explode=explode, autopct='%1.0f%%')
plt.title('Share of Online Cups by Drink, Q1')
plt.legend(drinks, title='Drink', loc='center left', bbox_to_anchor=(1, 0.5))
plt.show()
plt.figure(figsize=(8, 5))
plt.pie(cups, labels=drinks, startangle=90, explode=explode, autopct='%1.0f%%')
plt.title('Share of Online Cups by Drink, Q1')
plt.show()

# Task 2.8: Predict, then run: subplots
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
axes[0].bar(store_rev['store'], store_rev['revenue'], color='mediumpurple')
axes[0].set_title('Online Revenue by Store ($)')
axes[0].set_xlabel('Store')
axes[0].set_ylabel('Revenue ($)')
axes[1].pie(cups, labels=drinks, startangle=90)
axes[1].set_title('Share of Cups by Drink')
# Prediction: axes[2] causes IndexError because there are only two subplot axes.
# axes[2].plot(monthly['month'], monthly['cups_sold'])  # IndexError: index 2 out of bounds.
plt.tight_layout()
plt.show()

# Task 2.9: Save a figure for the report
plt.title('Online Revenue by Store, Q1')
plt.xlabel('Store')
plt.ylabel('Revenue ($)')
plt.bar(store_rev['store'], store_rev['revenue'], color='mediumpurple', width=0.6)
plt.savefig('bb_store_revenue.png', dpi=150)
print(os.path.exists('bb_store_revenue.png'))
plt.show()

# Reflection 1: With only y values, Matplotlib numbers the x-axis from 0 automatically.
# To show days 1 through 7, I would pass np.arange(1, 8) as the x values.
# Reflection 2: 'o:brown' fails because the fmt shortcut accepts single-letter color codes.
# The shortcut is useful for simple styles, but color='brown' is clearer for full color names.
# Reflection 3: The bar chart compares store revenue, the scatter plot checks sales against
# temperature, and the pie chart shows the share of cups by drink. A pie chart of monthly
# cups would hide the time trend, so a line chart is more useful there.
# Reflection 4: Five bins make the wait-time histogram less detailed, while 60 bins make
# it more uneven. Fifteen bins provide a clearer balance for showing the distribution.
# Reflection 5: Saving after plt.show() can produce an empty chart because the figure
# may be cleared or closed. Saving before showing preserves the finished bar chart.
