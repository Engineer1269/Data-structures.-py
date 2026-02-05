# Day 2: Data Structures 
students_list = []  # This is our "database"
num_students = int(input('How many students? '))
max_possible = 100 
running_sum = 0

for i in range(num_students):
    name = input(f"Enter name for student {i+1}: ")
    
    while True:
        score = float(input(f"Enter {name}'s score (0-{max_possible}): "))
        if 0 <= score <= max_possible:
            break
        print("Invalid score!")

    # Store data in a Dictionary
    student_data = {"name": name, "score": score}
    # Add that dictionary to our List
    students_list.append(student_data)
    running_sum += score

# --- SORTING ---
choice = input("\nSort by (1) Score or (2) Name? ")

if choice == '1':
    students_list.sort(key=lambda x: x['score'], reverse=True)
    print("\n--- Sorted by Highest Score ---")
elif choice == '2':
    students_list.sort(key=lambda x: x['name'])
    print("\n--- Sorted Alphabetically ---")

for s in students_list:
    print(f"{s['name']}: {s['score']}")

# --- SEARCHING ---
search_name = input("\nEnter a name to search for: ")
found = False

for s in students_list:
    if s['name'].lower() == search_name.lower():
        print(f"Found! {s['name']}'s score is {s['score']}")
        found = True
        break 

if not found:
    print("Student not found in database.")

# --- THE REPORT PHASE ---
print("\n--- FINAL STUDENT REPORT ---")
for s in students_list:
    print(f"Student: {s['name']} | Score: {s['score']}")

print(f"\nClass Average: {running_sum / num_students}")