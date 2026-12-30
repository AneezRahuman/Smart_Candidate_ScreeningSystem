candidates = [
    {
        "name": "Alex",
        "age":21,
        "degree":"BTech CSE",
        "experience": 3,
        "skills": ["Python", "SQL", "Machine Learning"],
        "Expected_salary":40000
    },
    {
        "name": "John",
        "age":19,
        "degree":"BTech IT",
        "experience": 1,
        "skills": ["Java", "C++"],
        "Expected_salary":20000
    },
    {
        "name": "Sarah",
        "age":21,
        "degree":"BTech CSE",
        "experience": 2,
        "skills": ["Python", "SQL"],
        "Expected_salary":25000
    },
    {
        "name": "David",
        "age":26,
        "degree":"BTech IT",
        "experience": 4,
        "skills": ["Java", "Python"],
        "Expected_salary":30000
    },
    {
        "name": "Arthur",
        "age":30,
        "degree":"BTech CSE",
        "experience": 5,
        "skills": ["Java", "Python","SQL"],
        "Expected_salary":40000

    }
]

eligible_count = 0

print("ELIGIBLE CANDIDATES")
print("===================")


for candidate in candidates:
    if candidate ["experience"] >=2 and "Python" in candidate["skills"] and candidate["Expected_salary"] <= 80000:
        print("Name:",candidate["name"])
        print("Skills:",candidate["skills"])
        print("Expected_salary:",candidate["Expected_salary"])
        print("-------------------")

        eligible_count += 1

print("Total eligible candidates: "+str(eligible_count))