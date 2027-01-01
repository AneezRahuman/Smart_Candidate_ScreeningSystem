candidates = [
    {
        "name": "Alex",
        "age":21,
        "degree":"BTech CSE",
        "experience": 3,
        "skills": ["Python", "SQL", "Machine Learning"],
        "Salary":40000
    },
    {
        "name": "John",
        "age":19,
        "degree":"BTech IT",
        "experience": 1,
        "skills": ["Java", "C++"],
        "Salary":20000
    },
    {
        "name": "Sarah",
        "age":21,
        "degree":"BTech CSE",
        "experience": 2,
        "skills": ["Python", "SQL"],
        "Salary":25000
    },
    {
        "name": "David",
        "age":26,
        "degree":"BTech IT",
        "experience": 4,
        "skills": ["Java", "Python"],
        "Salary":30000
    },
    {
        "name": "Arthur",
        "age":30,
        "degree":"BTech CSE",
        "experience": 5,
        "skills": ["Java", "Python","SQL"],
        "Salary":40000

    }
]

def display_all_candidates(candidate_list):
    print("\n========== ALL CANDIDATES ==========")

    for candidate in candidate_list:
        print(f"Name:{candidate['name']}")
        print(f"Age:{candidate['age']}")
        print(f"Degree:{candidate['degree']}")
        print(f"Experience:{candidate['experience']}")
        print(f"Skills:{candidate['skills']}")
        print(f"Expected Monthly Salary: ₹{candidate['Salary']}")
        print("-----------------------------------")


def check_eligibility(candidate):
    if(candidate['experience']>=2 and "Python" in candidate["skills"] and candidate['Salary']<=80000):
        return True
    else:
        return False

def filter_candidates(candidate_list):
    eligible_candidates = []
    for candidate in candidate_list:
        if check_eligibility(candidate):
            eligible_candidates.append(candidate)
    return eligible_candidates

def calculate_average_experience(candidate_list):
    if len(candidate_list) == 0:
        return 0

    total_experience = 0
    for candidate in candidate_list:
        total_experience += candidate['experience']

    average=total_experience/len(candidate_list)
    return average

def display_result(candidate_list):
    eligible_candidates = filter_candidates(candidate_list)
    print("\n========== ELIGIBLE CANDIDATES ==========")
    if len(eligible_candidates) == 0:
        print("No candidates eligible")
    else:
        for candidates in eligible_candidates:
            print(f"Name:{candidates['name']}")
            print(f"Age:{candidates['age']}")
            print(f"Degree:{candidates['degree']}")
            print(f"Experience:{candidates['experience']}")
            print(f"Skills:{candidates['skills']}")
            print(f"Expected Monthly Salary: {candidates['Salary']}")
            print("-----------------------------------")
        print(f"Total Eligible Candidates: {len(eligible_candidates)}")
        average=calculate_average_experience(eligible_candidates)
        print(f"Average Experience: {average:.2f} years")

def search_candidates(candidate_list,search_name):
    for candidate in candidate_list:
        if candidate['name'].lower() == search_name.lower():
            return candidate
    return None
display_all_candidates(candidates)
display_result(candidates)

# Search candidate
search_name = input("\nEnter candidate name: ")

result = search_candidates(candidates, search_name)

if result is not None:
    print("\nCandidate Found...")
    print(f"Name: {result['name']}")
    print(f"Degree: {result['degree']}")
    print(f"Experience: {result['experience']} years")
else:
    print("Candidate not found.")
