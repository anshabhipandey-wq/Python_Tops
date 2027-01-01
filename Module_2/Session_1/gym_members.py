# Ans - 1:

# members = [
#     ["Abhishek", 21, "Ahmedabad", 1500, True],
#     ["Rishi", 23, "Ahmedabad", 1200, False],
#     ["Kirti", 19, "Ahmedabad", 1600, True],  
#     ["Saloni", 20, "Ahmedabad", 1800, True],
#     ["Vipul", 22, "Ahmedabad", 1400, False],
#     ["Ujjwal", 24, "Ahmedabad", 2000, True]
# ]

# for i in members:
#     print(f"Name: {i[0]}, Age: {i[1]}, City: {i[2]}, Monthly Fee: {i[3]}, Active: {i[4]}")


# Ans - 2:

# members = [
#     ["Abhishek", 21, "Ahmedabad", 1500, True],
#     ["Rishi", 23, "Ahmedabad", 1200, False],
#     ["Kirti", 19, "Ahmedabad", 1600, True],  
#     ["Saloni", 20, "Ahmedabad", 1800, True],
#     ["Vipul", 22, "Ahmedabad", 1400, False],
#     ["Ujjwal", 24, "Ahmedabad", 2000, True]
# ]

# for i in members:
#     if i[2] == "Ahmedabad":
#         i[3] = i[3] + 200

# members[0][4] = False

# members[2][2] = "Rajkot"

# for i in members:
#     print(i)


# Ans - 3:

# members = [
#     ["Abhishek", 21, "Ahmedabad", 1500, True],
#     ["Rishi", 23, "Ahmedabad", 1200, False],
#     ["Kirti", 19, "Ahmedabad", 1600, True],  
#     ["Saloni", 20, "Ahmedabad", 1800, True],
#     ["Vipul", 22, "Ahmedabad", 1400, False],
#     ["Ujjwal", 24, "Ahmedabad", 2000, True]
# ]

# for i in members[:]:
#     if i[4] == False:
#         members.remove(i)

# removed = members.pop(0)
# print("Removed:", removed)

# print("Remaining members: ")

# for i in members:
#     print(i)



# Ans -4:

members = [
    ["Abhishek", 21, "Ahmedabad", 1500, True],
    ["Rishi", 23, "Ahmedabad", 1200, False],
    ["Kirti", 19, "Ahmedabad", 1600, True],  
    ["Saloni", 20, "Ahmedabad", 1800, True],
    ["Vipul", 22, "Ahmedabad", 1400, False],
    ["Ujjwal", 24, "Ahmedabad", 2000, True]
]

while True:
    print("-----Gym Member Menu-----")
    print("1. Show all")
    print("2. update fee by name")
    print("3. Remove by name")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        for i in members:
            print(i)

    elif choice == "2":
        name = input("Enter member name: ")
        found = False

        for i in range(len(members)):
            if members[i][0].lower() == name.lower():
                fee = int(input("Enter new fee: "))
                members[i][3] = fee
                print("Fee updated successfully")
                found = True
                break

        if found == False:
            print("Member not found")

    elif choice == "3":
        name = input("Enter member name: ")
        found = False

        for i in range(len(members)):
            if members[i][0].lower() == name.lower():
                removed = members.pop(i)
                print("Removed", removed)
                found = True
                break 
        if found == False:
            print("Member not found")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid Choice")


# Output:

# -----Gym Member Menu-----
# 1. Show all
# 2. update fee by name
# 3. Remove by name
# 4. Exit
# Enter your choice: 2
# Enter member name: Abhishek
# Enter new fee: 2000
# Fee updated successfully
# -----Gym Member Menu-----
# 1. Show all
# 2. update fee by name
# 3. Remove by name
# 4. Exit
# Enter your choice: 3
# Enter member name: Zoya
# Member not found
# -----Gym Member Menu-----
# 1. Show all
# 2. update fee by name
# 3. Remove by name
# 4. Exit
# Enter your choice: 1
# ['Abhishek', 21, 'Ahmedabad', 2000, True]
# ['Rishi', 23, 'Ahmedabad', 1200, False]
# ['Kirti', 19, 'Ahmedabad', 1600, True]
# ['Saloni', 20, 'Ahmedabad', 1800, True]
# ['Vipul', 22, 'Ahmedabad', 1400, False]
# ['Ujjwal', 24, 'Ahmedabad', 2000, True]
# -----Gym Member Menu-----
# 1. Show all
# 2. update fee by name
# 3. Remove by name
# 4. Exit
# Enter your choice: 4
# Thank you!