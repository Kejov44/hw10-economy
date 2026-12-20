# DOT 1019 - Homework 10
# Animal Crossing: New Horizons - Game Economy

def top(counts, n):
    pairs = []
    for key in counts:
        pairs.append((counts[key], key))

    pairs.sort(reverse=True)

    for i in range(min(n, len(pairs))):
        count, name = pairs[i]
        print(f"{i + 1}. {name:<20} {count:>8,}")


items = []

with open("acnh_items.csv", "r", encoding="utf-8") as f:
    for line in f:
        items.append(line.strip().split(","))

header = items.pop(0)

N = header.index("name")
C = header.index("category")
S = header.index("sell")
B = header.index("buy")

# Question 1 - Categories
categories = {}

for item in items:
    category = item[C]
    if category in categories:
        categories[category] += 1
    else:
        categories[category] = 1

print("QUESTION 1 - CATEGORIES")
top(categories, 5)


# Question 2 - Most expensive items
expensive = []

for item in items:
    if item[B] != "NA":
        expensive.append((int(item[B]), item[N]))

expensive.sort(reverse=True)

print()
print("QUESTION 2 - MOST EXPENSIVE")
for i in range(5):
    price, name = expensive[i]
    print(f"{i + 1}. {name:<25} {price:>10,} Bells")


# Question 3 - Average sell per category
sell_totals = {}
sell_counts = {}

for item in items:
    if item[S] != "NA":
        category = item[C]
        price = int(item[S])

        if category in sell_totals:
            sell_totals[category] += price
            sell_counts[category] += 1
        else:
            sell_totals[category] = price
            sell_counts[category] = 1

averages = {}

for category in sell_totals:
    averages[category] = sell_totals[category] / sell_counts[category]

average_pairs = []
for category in averages:
    average_pairs.append((averages[category], category))

average_pairs.sort(reverse=True)

print()
print("QUESTION 3 - AVERAGE SELL")
for average, category in average_pairs:
    print(f"{category:<20} {average:>10,.2f}")

highest_average, highest_category = average_pairs[0]
lowest_average, lowest_category = average_pairs[-1]

print(f"Most valuable category: {highest_category} ({highest_average:,.2f})")
print(f"Least valuable category: {lowest_category} ({lowest_average:,.2f})")


# Question 4 - The rule
both_count = 0
four_times = 0
sell_higher = 0

for item in items:
    if item[S] != "NA" and item[B] != "NA":
        sell = int(item[S])
        buy = int(item[B])
        both_count += 1

        if buy == sell * 4:
            four_times += 1
        if sell > buy:
            sell_higher += 1

print()
print("QUESTION 4 - THE RULE")
print(f"Items with both prices: {both_count:,}")
print(f"Items where buy is exactly 4 times sell: {four_times:,}")
print(f"Items where sell is higher than buy: {sell_higher:,}")
print("Most items sell for about one quarter of their buying price.")
print("This makes buying convenient, but selling is not an easy way to earn money.")


# Question 5 - My question:
# Which categories have the most items that cannot be bought?
not_buyable = {}

for item in items:
    if item[B] == "NA":
        category = item[C]
        if category in not_buyable:
            not_buyable[category] += 1
        else:
            not_buyable[category] = 1

print()
print("QUESTION 5 - ITEMS THAT CANNOT BE BOUGHT")
top(not_buyable, 5)


# Question 6 - One report
total_items = len(items)
not_buyable_count = 0
for item in items:
    if item[B] == "NA":
        not_buyable_count += 1

print()
print("=" * 42)
print("ANIMAL CROSSING ECONOMY REPORT".center(42))
print("=" * 42)
print(f"Total items                  {total_items:>10,}")
print(f"Categories                   {len(categories):>10,}")
print("-" * 42)
print("TOP 5 CATEGORIES")
top(categories, 5)
print("-" * 42)
print("MOST EXPENSIVE ITEM")
print(f"{expensive[0][1]:<28} {expensive[0][0]:>10,}")
print("AVERAGE SELL")
print(f"Highest: {highest_category} ({highest_average:,.2f})")
print(f"Lowest : {lowest_category} ({lowest_average:,.2f})")
print("-" * 42)
print(f"Items with no buy price       {not_buyable_count:>10,}")
print(f"Buy price is 4x sell price    {four_times:>10,}")
print("=" * 42)

# Q4 note: Compare buy and sell prices only when both values are available.

# Q5 note: Count items with NA buy prices and group them by category.

# Q6 note: Display a compact summary of the main economy findings.
