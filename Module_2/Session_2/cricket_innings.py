# Ans -1:

# overs = [10, 8, 5, 15, 4, 10, 18, 14, 11, 3,
#          14, 9, 16, 3, 20, 8, 10, 2, 13, 22]

# total = 0
# count = 0

# for i in overs:
#     total = total + i

#     if i >= 10:
#         count = count + 1

# print("Team: Sabarmati Strikers")
# print("Total Score:", total)
# print("Overs with 10 or more runs:", count)

# output
# Team: Sabarmati Strikers
# Total Score: 215
# Overs with 10 or more runs: 12

# Ans - 2:

# overs = [6, 12, 8, 15, 4, 10, 18, 7, 11, 3,
#          14, 9, 16, 5, 20, 8, 10, 2, 13, 22]

# highest = overs[0]
# lowest = overs[0]

# high_over = 1
# low_over = 1

# for i in range(len(overs)):
#     print(f"Over {i+1}: {overs[i]}")

#     if overs[i] > highest:
#         highest = overs[i]
#         high_over = i+1

#     if overs[i] < lowest:
#         lowest = overs[i]
#         low_over = i+1

# print("Highest run overs:", high_over)
# print("Highest run", highest)

# print("Lowest run overs:", low_over)
# print("Lowest run", lowest)


# Ans - 3:

# overs = [6, 12, 8, 15, 4, 10, 18, 7, 11, 3,
#          14, 9, 16, 5, 20, 8, 10, 2, 13, 22]

# cumulative = []

# for i in range(len(overs)):
#     if i == 0:
#         cumulative.append(overs[i])
#     else:
#         cumulative.append(cumulative[i-1]+overs[i])

#     print(f"Over {i+1}: Runs = {overs[i]}, Total = {cumulative[i]}")


# Ans - 4:

def check_milestones(overs):
    cumulative = []
    total = 0


    for i in range(len(overs)):
        total = total + overs[i]
        cumulative.append(total)


    milestones = [50,100,150]

    for target in milestones:
        found = False

        for i in range(len(overs)):
            if cumulative[i] >= target:
                print(f"{target} runs: Over {i+1}")
                found = True
                break

        if found == False:
            print(f"{target} runs: not reached")

overs = [6, 12, 8, 15, 4, 10, 18, 7, 11, 3,
         14, 9, 16, 5, 20, 8, 10, 2, 13, 22]

print("20-over Innings")
check_milestones(overs)

overs = [6, 12, 8, 15, 4, 10, 18, 7]

print("\n 8-over Innings")
check_milestones(overs)


# Output
# 20-over Innings 
# 50 runs: Over 6
# 100 runs: Over 11
# 150 runs: Over 15

#  8-over Innings
# 50 runs: Over 6
# 100 runs: not reached
# 150 runs: not reached