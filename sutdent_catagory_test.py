## Student Category Calculator (Stage 2)

# Category dataset: (mark, category name),that is sorted from low to high.
CATEGORIES = [
    (0,"No Submission"),
    (5,"Fail"),(15,"Fail"),(25,"Fail"),
    (32,"Condonable Fail"),(35,"Condonable Fail"),(38,"Condonable Fail"),
    (42,"Third"),(45,"Third"),(48,"Third"),
    (52,"Lower Second"),(55,"Lower Second"),(58,"Lower Second"),
    (62,"Upper Second"),(65,"Upper Second"),(68,"Upper Second"),
    (72,"First"),(75,"First"),(78,"First"),
    (82,"Upper First"),(85,"Upper First"),(92,"Upper First"),
    (100,"Gold Standard"),
]

# Weights for Coursework 1, Coursework 2, Coursework 3 and the Final Exam.
WEIGHTS = [10, 20, 30, 40]
PROMPTS = ["Coursework 1", "Coursework 2", "Coursework 3", "Final Exam"]

def calculate_overall_score(scores):
    ## this Returns the weighted overall score from 0 to 100 from a list of 4 scores.
    total = 0
    for score, weight in zip(scores, WEIGHTS):
        total += score * weight / 100
    # Rounding to 4 decimals removes tiny floating point errors
    return round(total, 4)

def determine_category(overall):
    ## Returns (rounded_mark, category_name) for the nearest category mark.
    ## Halfway scores rounded up and Scores at or beyond 0 / 100 are clamped.
    
    if overall <= 0:
        return CATEGORIES[0]
    if overall >= 100:
        return CATEGORIES[-1]
    for i in range(len(CATEGORIES) - 1):
        low, high = CATEGORIES[i], CATEGORIES[i + 1]
        if low[0] <= overall <= high[0]:
            if overall - low[0] < high[0] - overall:  # clearly closer to low
                return low
            return high  # closer to high, or exactly halfway

def ask_score(component):
    ##Ask until the user types a number from 0 to 100, then return it.
    while True:
        try:
            value = float(input(f"Enter the {component} score (0-100): "))
            if 0 <= value <= 100:
                return value
        except ValueError:
            pass  # text such as 'abc' cannot be converted to a number
        print("The input you entered was invalid. Please enter a number from 0 to 100.")

def main():
    ## Reads student until 'end' and print each student's score and category.
    students = {}  # student ID is equal to overall score and is stored in this dictionary
    print("Student Category Calculator")
    print("Type 'end' as the student ID to stop.\n")

    while True:
        student_id = input("Enter student ID (2 digits) or 'end': ").strip()
        if student_id.lower() == "end":
            break
        if not (len(student_id) == 2 and student_id.isdigit()):
            print("The input you entered was invalid. The ID must be 2 digits.")
            continue
        if student_id in students:
            print("The input you entered was invalid. That ID was already used.")
            continue

        scores = [ask_score(name) for name in PROMPTS]
        overall = calculate_overall_score(scores)
        students[student_id] = overall
        mark, category = determine_category(overall)
        print(f"Student {student_id}: score {mark} -> {category}\n")  # mark is an integer
    print("Summary (ID: overall score before rounding):", students)

if __name__ == "__main__":
    main()
