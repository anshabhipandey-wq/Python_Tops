# Ans - 1:

# students = ["Abhi", "Vipul", "Nishant", "Shubh", "Ayush",
#             "Ujjwal", "Prashant", "Chandan"]

# fees = [1000, 1500, 1200, 2000, 800, 2500, 2200, 1800]

# fee_book = dict(zip(students, fees))

# for name, fee in fee_book.items():
#     print(f"{name}: Rs.{fee}")

# Ans - 2:

# students = ["Abhi", "Vipul", "Nishant", "Shubh", "Ayush",
#             "Ujjwal", "Prashant", "Chandan"]

# fees = [1000, 1500, 1200, 2000, 800, 2500, 2200, 1800]


# status = ["Paid", "Pending", "Paid", "Pending", 
#           "paid", "Pending", "Paid", "Pending"]

# fee_book = dict(zip(students,fees))

# for name, fee in fee_book.items():
#     print(f"{name}: Rs.{fee}")

# paid_status = {}

# for i in range(len(students)):
#     paid_status[students[i]] = status[i]


# print("\nPending Students:")

# for name, payment in paid_status.items():
#     if payment == "Pending":
#         print(name)


# Ans - 3:

# students = ["Abhi", "Vipul", "Nishant", "Shubh", "Ayush",
#             "Ujjwal", "Prashant", "Chandan"]

# fees = [1000, 1500, 1200, 2000, 800, 2500, 2200, 1800]


# status = ["Paid", "Pending", "Paid", "Pending", 
#           "paid", "Pending", "Paid", "Pending"]

# fee_book = dict(zip(students,fees))

# for name, fee in fee_book.items():
#     print(f"{name}: Rs.{fee}")

# paid_status = {}

# for i in range(len(students)):
#     paid_status[students[i]] = status[i]


# print("\nPending Students:")

# for name, payment in paid_status.items():
#     if payment == "Pending":
#         print(name)

# ladger = {}

# for name, fee in fee_book.items():
#     ladger[name] = {
#         "fee": fee,
#         "status": paid_status[name]
#     }

# total_pending = 0
# paid_count = 0

# for name, details in ladger.items():
#     if details["status"] == "Pending":
#         total_pending += details["fee"]

#     elif details["status"] == "Paid":
#         paid_count += 1

# print("Total Pending Amount: Rs.", total_pending)
# print("Number of Students Paid:", paid_count)



# Ans - 4:

students = ["Abhi", "Vipul", "Nishant", "Shubh", "Ayush",
            "Ujjwal", "Prashant", "Chandan"]

fees = [1000, 1500, 1200, 2000, 800, 2500, 2200, 1800]


status = ["Paid", "Pending", "Paid", "Pending", 
          "paid", "Pending", "Paid", "Pending"]

def lists_to_dict(keys, values):
    if len(keys) != len(values):
        print("Lists differ in length")
        return {}

    return dict(zip(keys, values))

fee_book = lists_to_dict(students, fees)

paid_status = {}

for i in range(len(students)):
    paid_status[students[i]] = status[i]

ledger = {}

for name, fee in fee_book.items():
    ledger[name] = {
        "fee": fee,
        "status": paid_status[name]
    }

print("Test 1: 8 names and 8 fees")

total_pending = 0
paid_count = 0

for name, details in ledger.items():

    if details["status"] == "Pending":
        total_pending += details["fee"]

    elif details["status"] == "Paid":
        paid_count += 1

print("Total Pending Amount: ₹", total_pending)
print("Number of Students Paid:", paid_count)


print("\nTest 2: 8 names and 7 fees")

short_fees = [1000, 1500, 1200, 2000, 800, 1800, 2500]

result = lists_to_dict(students, short_fees)

print(result)

# Output:
# Test 1: 8 names and 8 fees
# Total Pending Amount: ₹ 7800
# Number of Students Paid: 3

# Test 2: 8 names and 7 fees
# Lists differ in length
# {}