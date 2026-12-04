from standards import offerings, comment_codes


def get_number(prompt, low, high):
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print(f"Please enter a valid score {low} - {high}: ")
            continue

        if low <= value <= high:
            return value

        print(f"Out of range. Please enter a number from {low} to {high}.")


def get_name():
    return input("\nBefore we begin who is being assessed today? (data is not stored): ")


def choose_exam_type(student):
    options = {
        "technical": ["1.", "1", "one", "tech", "technical", "technical skills", "technical skills only"],
        "repertoire": ["2.", "2", "two", "rep", "repertoire", "repertoire only"],
        "both": ["3.", "3", "three", "both", "technical skills and repertoire", "technical skills & repertoire", "repertoire and technical skills", "repertoire & technical skills"],
    }

    lookup = {}
    for exam_type, answers in options.items():
        for answer in answers:
            lookup[answer] = exam_type

    print("\nExam Types")
    print("1. Technical Skills Only")
    print("2. Repertoire Only")
    print("3. Technical Skills & Repertoire")

    choice = input(f"\nWhich kind of mock exam is {student} taking today? ").strip().lower()
    while choice not in lookup:
        print("Exam type not recognized")
        choice = input("Please try again: ").strip().lower()

    return lookup[choice]


def choose_exam(student):
    print("\nExam Offerings")
    for course in offerings:
        print(f"- {course}: {offerings[course]["name"]}")

    lookup = {}
    for key in offerings:
        lookup[key.lower()] = key

    choice = input(f"\nWhich exam level is {student} preparing for? ")
    while choice.strip().lower() not in lookup:
        print("Exam doesn't match offerings")
        choice = input("Please try again: ")

    return lookup[choice.strip().lower()]


def preview_exam(exam):
    print(f"\nLet's begin {offerings[exam]["name"]}\nThis exam contains {len(offerings[exam]["sections"])} section(s):\n")

    for num, section in enumerate(offerings[exam]["sections"], start=1):
        print(f"{num}. {section} - {len(offerings[exam]["sections"][section]["items"])} items")

    ready = input(f"\nType READY when you are ready to begin with section 1: {list(offerings[exam]["sections"])[0]} ")
    while ready != "READY":
        ready = input("Answer not accepted try again ")


def get_yes_no(prompt):
    answers = {"y": True, "yes": True, "n": False, "no": False}
    choice = input(prompt).strip().lower()
    while choice not in answers:
        choice = input("Please answer y or n: ").strip().lower()
    return answers[choice]


def get_comments(title, instrument):
    instrument_categories = ("Piano", "Guitar", "Voice")

    print(f"\n--- Comments: {title} ---")
    lookup = {}
    for category, codes in comment_codes.items():
        if category in instrument_categories and category != instrument:
            continue
        print(f"\n{category}")
        for code, desc in codes.items():
            print(f"  - {code}: {desc}")
        lookup.update(codes)
    print()

    comments = []
    prompt = "Comment code ('undo' to remove last, 'done' to finish): "
    code = input(prompt).strip().lower()
    while code != "done":
        if code == "undo":
            if comments:
                print(f"Removed: {comments.pop()}")
            else:
                print("Nothing to undo")
        elif code in lookup:
            comments.append(lookup[code])
        else:
            print("Code not recognized")
        code = input(prompt).strip().lower()

    return comments


def run_repertoire(student, exam):
    pieces = offerings[exam]["repertoire"]
    results = []

    print(f"\n--- Repertoire: {len(pieces)} piece(s) ---")
    for num, piece in enumerate(pieces, start=1):
        print(f"\nPiece {num}/{len(pieces)} - {piece['label']}")
        title = input("Title: ").strip()
        memorized = get_yes_no(f"Is {student} performing this from memory? (y/n): ")
        comments = get_comments(title, offerings[exam]["instrument"])

        results.append({
            "label": piece["label"],
            "title": title,
            "memorized": memorized,
            "memory_earned": piece["memory_points"] if memorized else 0,
            "memory_possible": piece["memory_points"],
            "comments": comments,
        })

    return results


def run_exam(exam):
    total = 0
    results = {}

    for num, section in enumerate(offerings[exam]["sections"], start=1):
        current = offerings[exam]["sections"][section]
        print(f"{num}/{len(offerings[exam]["sections"])} - {section}")
        section_total = 0

        for item in current["items"]:
            print(item, " - Section Score: ", round(section_total, 2), " Total Score: ", round(total, 2))
            score = get_number(f"{item} score (0-5): ", 0, 5)
            section_total = section_total + current["Weight"]*score/5

        total = total + section_total
        results[section] = section_total

    return results


def print_summary(student, exam, results):
    total = sum(results.values())
    max_total = 0

    print(f"--- Results for {student}: {offerings[exam]["name"]} ---")
    for section in offerings[exam]["sections"]:
        current = offerings[exam]["sections"][section]
        section_max = current["Weight"] * len(current["items"])
        print(f"{section}:          {round(results[section], 2)} / {round(section_max, 2)}")
        max_total = max_total + section_max
    print(f"Total:          {round(total, 2)} / {round(max_total, 2)} ({round(100*total/max_total, 2)}%)")


if __name__ == "__main__":
    print("Hello instructor! \nThanks for using this project to assess your student's readiness for their RCM examination. ")
    student = get_name()
    exam_type = choose_exam_type(student)
    exam = choose_exam(student)

    if exam_type in ("repertoire", "both"):
        repertoire_results = run_repertoire(student, exam)
        print(repertoire_results)  # temporary until the repertoire summary is built

    if exam_type in ("technical", "both"):
        preview_exam(exam)
        results = run_exam(exam)
        print_summary(student, exam, results)
