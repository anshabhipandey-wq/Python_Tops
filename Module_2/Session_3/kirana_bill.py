# Ans - 1:

# items = ["Rice", "Sugar", "Milk", "Oil",
#          "Salt", "Tea", "Flour", "Biscuits"]

# prices = [49.5, 45.75, 28.5, 112.75,
#           20.5, 150.25, 42.5, 10.75]

# qty = [2, 3, 4, 1, 2, 1, 5, 3]

# for item, price, q in zip(items, prices, qty):
#     amount = round(price*q, 2)
#     print(f"{item}: Rs:{amount:.2f}")


# Ans - 2:

# items = ["Rice", "Sugar", "Milk", "Oil",
#          "Salt", "Tea", "Flour", "Biscuits"]

# prices = [49.5, 45.75, 28.5, 112.75,
#           20.5, 150.25, 42.5, 10.75]

# qty = [2, 3, 4, 1, 2, 1, 5, 3]


# line_totals = []
# bill_total = 0
# base_total = 0

# for item, price, q in zip(items, prices, qty):
#     amount = price * q
#     gst = amount * 0.05
#     line_total = round(amount + gst, 2)

#     line_totals.append(line_total)
#     bill_total = bill_total + line_total
#     base_total = base_total + amount

#     print(f"{item}: Rs:{line_total:.2f}")

# total_gst = round(bill_total - base_total, 2)

# print(f"\nBill Total: Rs:{bill_total:.2f}")
# print(f"Total GST: Rs:{total_gst:.2f}")

# Ans - 3:

# print("\n----- Top 3 costliest items -----")

# combined = list(zip(line_totals, items))

# sorted_items = sorted(combined, reverse=True)

# for amount, name in sorted_items[:3]:
#     print(f"{name}: Rs:{amount:.2f}")

# Ans - 4:

items = ["Rice", "Sugar", "Milk", "Oil",
         "Salt", "Tea", "Flour", "Biscuits"]

prices = [49.5, 45.75, 28.5, 112.75,
          20.5, 150.25, 42.5, 10.75]

qty = [2, 3, 4, 1, 2, 1, 5, 3]

line_totals = []
premium_items = []

bill_total = 0
base_total = 0

for item, price, q in zip(items, prices, qty):
    amount = price * q
    gst = amount * 0.05
    line_total = round(amount + gst, 2)

    line_totals.append(line_total)
    bill_total = bill_total + line_total
    base_total = base_total + amount

    print(f"{item}: ₹{line_total:.2f}")

total_gst = round(bill_total - base_total, 2)

print(f"\nBill Total: ₹{bill_total:.2f}")
print(f"Total GST: ₹{total_gst:.2f}")

print("\n----- Top 3 costliest items -----")

combined = list(zip(line_totals, items))
sorted_items = sorted(combined, reverse=True)

for amount, name in sorted_items[:3]:
    print(f"{name}: ₹{amount:.2f}")

        
for item, price in zip(items, prices):
    if price > 100:
        premium_items.append(item)

premium_items.sort()

print("\nPremium items")
print(premium_items)