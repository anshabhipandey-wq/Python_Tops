# Ans -1: 

# routes = (
#     ("Surya Express", "Surat", "Mumbai", "08:30", 284, True),
#     ("Himalaya Express", "Delhi", "Dehradun", "06:45", 250, False),
#     ("Royal Express", "Jaipur", "Ahmedabad", "10:15", 660, True),
#     ("Ganga Express", "Lucknow", "Kanpur", "09:00", 90, False),
#     ("Ocean Express", "Mumbai", "Goa", "14:30", 590, True),
#     ("Shakti Express", "Pune", "Nashik", "16:45", 210, False)
# )

# for route in routes:
#     print(f"Train: {route[0]} | From: {route[1]} | To: {route[2]} | Departure: {route[3]} | Distance: {route[4]} km | AC : {route[5]}")



# Ans -2:

# routes = (
#     ("Surya Express", "Surat", "Mumbai", "08:30", 284, True),
#     ("Himalaya Express", "Delhi", "Dehradun", "06:45", 250, False),
#     ("Royal Express", "Jaipur", "Ahmedabad", "10:15", 660, True),
#     ("Ganga Express", "Lucknow", "Kanpur", "09:00", 90, False),
#     ("Ocean Express", "Mumbai", "Goa", "14:30", 590, True),
#     ("Shakti Express", "Pune", "Nashik", "16:45", 210, False)
# )

# print("cities and last two fields")

# for route in routes:
#     print("Train:", route[0])
#     print("Cities:", route[1:3])
#     print("Last Two Fields:", route[-2:])
#     print()

# print("first three routes")

# for route in routes[:3]:
#     print(route)

# print("\nEvery second route")

# for route in routes[::2]:
#     print(route)



# Ans - 3:
# routes = (
#     ("Surya Express", "Surat", "Mumbai", "08:30", 284, True),
#     ("Himalaya Express", "Delhi", "Dehradun", "06:45", 250, False),
#     ("Royal Express", "Jaipur", "Ahmedabad", "10:15", 660, True),
#     ("Ganga Express", "Lucknow", "Kanpur", "09:00", 90, False),
#     ("Ocean Express", "Mumbai", "Goa", "14:30", 590, True),
#     ("Shakti Express", "Pune", "Nashik", "16:45", 210, False)
# )

# def reschedule(routes, index, new_time):
#     if index < 0 or index >= len(routes):
#         print("Invalid route number")
#         return routes

#     routes_list = list(routes)

#     route = list(routes_list[index])

#     route[3] = new_time

#     routes_list[index] = tuple(route)

#     return tuple(routes_list)

# print("old routes:")
# print(routes)

# new_routes = reschedule(routes, 0, "12:30")

# print("\nNew routes:")
# print(new_routes)


# Ans - 4:

routes = (
    ("Surya Express", "Surat", "Mumbai", "08:30", 284, True),
    ("Himalaya Express", "Delhi", "Dehradun", "06:45", 250, False),
    ("Royal Express", "Jaipur", "Ahmedabad", "10:15", 660, True),
    ("Ganga Express", "Lucknow", "Kanpur", "09:00", 90, False),
    ("Ocean Express", "Mumbai", "Goa", "14:30", 590, True),
    ("Shakti Express", "Pune", "Nashik", "16:45", 210, False)
)

def fare(route):
    distance = route[4]
    ac = route[5]

    if ac == True:
        price = distance * 2.10
    else:
        price = distance * 1.20

    return round(price, 2)

def reschedule(routes, index, new_time):
    if index < 0 or index >= len(routes):
        print("invalid route number")
        return routes

    routes_list = list(routes)
    route = list(routes_list[index])

    route[3] = new_time

    routes_list[index] = tuple(route)

    return tuple(routes_list)

print("Train fare table")
print("-" * 65)

print(f"{'Train Name': <20}{'From': <15}{'To': <15}{'Fare (rs.)': <10}")
print("-" * 65)

for route in routes:
    print(f"{route[0]: <20}{route[1]: <15}{route[2]: <15}{fare(route):.2f}")

print("-" * 65)

print("\nold routes:")
print(routes)

new_routes = reschedule(routes,2,"12:30")

print("\nNew routes:")
print(new_routes)

print("\ntesting index 8:")
invalid_routes = reschedule(routes, 8, "15:00")

print("returned routes:")
print(invalid_routes)


# output:
# Train fare table
# -----------------------------------------------------------------
# Train Name          From           To             Fare (rs.)
# -----------------------------------------------------------------
# Surya Express       Surat          Mumbai         596.40
# Himalaya Express    Delhi          Dehradun       300.00
# Royal Express       Jaipur         Ahmedabad      1386.00
# Ganga Express       Lucknow        Kanpur         108.00
# Ocean Express       Mumbai         Goa            1239.00
# Shakti Express      Pune           Nashik         252.00
# -----------------------------------------------------------------

# old routes:
# (('Surya Express', 'Surat', 'Mumbai', '08:30', 284, True), ('Himalaya Express', 'Delhi', 'Dehradun', '06:45', 250, False), ('Royal Express', 'Jaipur', 'Ahmedabad', '10:15', 660, True), ('Ganga Express', 'Lucknow', 'Kanpur', '09:00', 90, False), ('Ocean Express', 'Mumbai', 'Goa', '14:30', 590, True), ('Shakti Express', 'Pune', 'Nashik', '16:45', 210, False))

# New routes:
# (('Surya Express', 'Surat', 'Mumbai', '08:30', 284, True), ('Himalaya Express', 'Delhi', 'Dehradun', '06:45', 250, False), ('Royal Express', 'Jaipur', 'Ahmedabad', '12:30', 660, True), ('Ganga Express', 'Lucknow', 'Kanpur', '09:00', 90, False), ('Ocean Express', 'Mumbai', 'Goa', '14:30', 590, True), ('Shakti Express', 'Pune', 'Nashik', '16:45', 210, False))

# testing index 8:
# invalid route number
# returned routes:
# (('Surya Express', 'Surat', 'Mumbai', '08:30', 284, True), ('Himalaya Express', 'Delhi', 'Dehradun', '06:45', 250, False), ('Royal Express', 'Jaipur', 'Ahmedabad', '10:15', 660, True), ('Ganga Express', 'Lucknow', 'Kanpur', '09:00', 90, False), ('Ocean Express', 'Mumbai', 'Goa', '14:30', 590, True), ('Shakti Express', 'Pune', 'Nashik', '16:45', 210, False))