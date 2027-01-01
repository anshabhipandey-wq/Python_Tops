# Ans - 1:

# rooms = {
#     "R101": {"occupant": "Rahul", "rent": 4500, "sharing": 3},
#     "R102": {"occupant": "Amit", "rent": 6000, "sharing": 2},
#     "R103": {"occupant": None, "rent": 8000, "sharing": 1},
#     "R104": {"occupant": "Neha", "rent": 5500, "sharing": 2},
#     "R105": {"occupant": None, "rent": 4000, "sharing": 3},
#     "R106": {"occupant": "Priya", "rent": 9000, "sharing": 1}
# }

# for room, details in rooms.items():
#     occupant = details["occupant"]

#     if occupant is None:
#         occupant = "Vacant"

#     print(f"Room: {room} | Occupant: {occupant} | Rent: Rs.{details['rent']}")


# Ans - 2: 

# rooms = {
#     "R101": {"occupant": "Rahul", "rent": 4500, "sharing": 3},
#     "R102": {"occupant": "Amit", "rent": 6000, "sharing": 2},
#     "R103": {"occupant": None, "rent": 8000, "sharing": 1},
#     "R104": {"occupant": "Neha", "rent": 5500, "sharing": 2},
#     "R105": {"occupant": None, "rent": 4000, "sharing": 3},
#     "R106": {"occupant": "Priya", "rent": 9000, "sharing": 1}
# }

# print("Before changes:")

# for room, details in rooms.items():
#     occupant = details["occupant"]

#     if occupant is None:
#         occupant = "Vacant"

#     print(f"Room: {room} | Occupant: {occupant} | Rent: Rs.{details['rent']}")

# for room, details in rooms.items():
#     if details["sharing"] == 1:
#         details["rent"] = round(details["rent"] * 1.10)

# rooms["R103"]["occupant"] = "Meera"
# rooms["R102"]["occupant"] = None

# print("\nAfter changes:")

# for room, details in rooms.items():
#     occupant = details["occupant"]

#     if occupant is None:
#         occupant = "Vacant"

#     print(f"Room: {room} | Occupant: {occupant} | Rent: Rs.{details['rent']}")


# Ans - 3:

# rooms = {
#     "R101": {
#         "occupant": "Rahul", "rent": 4500, "sharing": 3,
#         "meals": {"breakfast": True, "lunch": True, "dinner": False}
#     },
#     "R102": {
#         "occupant": None, "rent": 6000, "sharing": 2,
#         "meals": {"breakfast": True, "lunch": False, "dinner": True}
#     },
#     "R103": {
#         "occupant": "Meera", "rent": 8800, "sharing": 1,
#         "meals": {"breakfast": True, "lunch": True, "dinner": True}
#     },
#     "R104": {
#         "occupant": "Neha", "rent": 5500, "sharing": 2,
#         "meals": {"breakfast": False, "lunch": True, "dinner": True}
#     },
#     "R105": {
#         "occupant": None, "rent": 4000, "sharing": 3,
#         "meals": {"breakfast": False, "lunch": True, "dinner": False}
#     },
#     "R106": {
#         "occupant": "Priya", "rent": 9900, "sharing": 1,
#         "meals": {"breakfast": True, "lunch": False, "dinner": True}
#     }
# }

# print("Monthly Room Bills")
# print("-" * 65)

# for room, details in rooms.items():

#     if details["occupant"] is not None:

#         daily_cost = 0

#         if details["meals"]["breakfast"]:
#             daily_cost += 30

#         if details["meals"]["lunch"]:
#             daily_cost += 60

#         if details["meals"]["dinner"]:
#             daily_cost += 60

#         meal_bill = daily_cost * 30

#         total_bill = details["rent"] + meal_bill

#         print(f"Room: {room} | Name: {details['occupant']} | Rent: Rs.{details['rent']} | Meals: Rs.{meal_bill} | Total: Rs.{total_bill}")


# Ans - 4: 

rooms = {
    "R101": {
        "occupant": "Rahul", "rent": 4500, "sharing": 3,
        "meals": {"breakfast": True, "lunch": True, "dinner": False}
    },
    "R102": {
        "occupant": None, "rent": 6000, "sharing": 2,
        "meals": {"breakfast": True, "lunch": False, "dinner": True}
    },
    "R103": {
        "occupant": "Meera", "rent": 8800, "sharing": 1,
        "meals": {"breakfast": True, "lunch": True, "dinner": True}
    },
    "R104": {
        "occupant": "Neha", "rent": 5500, "sharing": 2,
        "meals": {"breakfast": False, "lunch": True, "dinner": True}
    },
    "R105": {
        "occupant": None, "rent": 4000, "sharing": 3,
        "meals": {"breakfast": False, "lunch": True, "dinner": False}
    },
    "R106": {
        "occupant": "Priya", "rent": 9900, "sharing": 1,
        "meals": {"breakfast": True, "lunch": False, "dinner": True}
    }
}

room = input("Enter room number: ").strip().upper()

if room in rooms:
    details = rooms[room]

    if details["occupant"] is None:
        print("Vacant")

    else:
        daily_cost = 0

        if details["meals"]["breakfast"]:
            daily_cost += 30

        if details["meals"]["lunch"]:
            daily_cost += 60

        if details["meals"]["dinner"]:
            daily_cost += 60

        meal_bill = daily_cost * 30
        total_bill = details["rent"] + meal_bill

        print("Occupant:", details["occupant"])
        print("Monthly Rent: ₹", details["rent"])
        print("Monthly Meal Bill: ₹", meal_bill)
        print("Total Monthly Bill: ₹", total_bill)

else:
    print("Room not found")

# output:

# output 1:
# Enter room number: R102
# Vacant

# output 2:
# Enter room number: R103
# Occupant: Meera
# Monthly Rent: ₹ 8800
# Monthly Meal Bill: ₹ 4500
# Total Monthly Bill: ₹ 13300

# output 3:
# Enter room number: R999
# Room not found