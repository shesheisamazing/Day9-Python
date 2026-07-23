total_chores = 4
original_count = total_chores
print(f"You have {original_count} chores to finish today. \n")
completed_count = 0
chore_num = 1
while chore_num <= total_chores:
    if chore_num == 1: next_chore = "Make your bed."
    elif chore_num == 2: next_chore = "Do your homework."
    elif chore_num == 3: next_chore = "Make food for yourself."
    else:
        next_chore = "Clean the dishes."
    answer = input(f"Have you finished {next_chore}? Yes or no.")
    if answer == "yes":
        completed_count = completed_count+1
        chore_num = chore_num+1
        print("Great job! Chore completed.")
    else:
        print("Finish your chores.")
    print("Chores remaining: ", total_chores - completed_count)
    print()
print("All chores completed. Great work! You have completed all your chores.")
print("Now let´s safely check infinite loop.")
test_value = 0
safety_counter = 0
while test_value <= 0:
    print("The condition never changes. So this would run forever.")
    safety_counter+=1
    if safety_counter == 3:
        print("Stopping here on purpose. A real infinite loop never stops.")
        break
print("Chore checklist summary: ")
print("Chores assigned today:" , original_count)
print("Chores completed: " , completed_count)
print("Chores remaining: " , total_chores-completed_count)
