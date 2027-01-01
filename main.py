
candidates = [
    {"name": "Alex", "experience": 2, "salary": 40000,
     "skills": ["Python", "SQL"]},

    {"name": "Sarah", "experience": 4, "salary": 60000,
     "skills": ["Python", "Java"]},

    {"name": "John", "experience": 1, "salary": 25000,
     "skills": ["HTML", "CSS"]},

    {"name": "David", "experience": 5, "salary": 75000,
     "skills": ["Python", "AI"]},

    {"name": "Emma", "experience": 3, "salary": 50000,
     "skills": ["Java", "SQL"]}
]


# 1. Display all candidates
def display(candidate_list):
    if not candidate_list:
        print("No candidates found.")
        return

    for candidate in candidate_list:
        print("-------------------------")
        print("Name:", candidate["name"])
        print("Experience:", candidate["experience"])
        print("Salary:", candidate["salary"])
        print("Skills:", candidate["skills"])


# 2. Calculate average experience
def average_experience(candidate_list):
    if not candidate_list:
        return 0

    total = 0

    for candidate in candidate_list:
        total += candidate["experience"]

    return total / len(candidate_list)


# 3. Find most experienced candidate
def filter_most_experience(candidate_list):
    if not candidate_list:
        return None

    most_experience = candidate_list[0]

    for candidate in candidate_list:
        if candidate["experience"] > most_experience["experience"]:
            most_experience = candidate

    return most_experience


# 4. Filter candidates by skill
def filter_skills(candidate_list):
    python_skills = []

    for candidate in candidate_list:
        if "Python" in candidate["skills"]:
            python_skills.append(candidate)

    return python_skills


# 5. Filter candidates by salary range
def filter_salary(candidate_list):
    salary_list = []

    for candidate in candidate_list:
        if 30000 <= candidate["salary"] <= 60000:
            salary_list.append(candidate)

    return salary_list


# Main menu
def main():

    while True:

        print("\n===== CANDIDATE ANALYTICS =====")
        print("1. Display all candidates")
        print("2. Calculate average experience")
        print("3. Find most experienced candidate")
        print("4. Filter candidates by skill")
        print("5. Display candidates within salary range")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            display(candidates)

        elif choice == "2":
            result = average_experience(candidates)
            print("Average experience:", result, "years")

        elif choice == "3":
            result = filter_most_experience(candidates)

            if result:
                print("Most experienced candidate:", result["name"])
                print("Experience:", result["experience"], "years")
            else:
                print("No candidates found.")

        elif choice == "4":
            result = filter_skills(candidates)
            print("Candidates with Python skills:")
            display(result)

        elif choice == "5":
            result = filter_salary(candidates)
            print("Candidates within salary range:")
            display(result)

        elif choice == "6":
            print("Exiting Candidate Analytics...")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()

