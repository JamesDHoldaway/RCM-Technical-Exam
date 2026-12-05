import json
from collections import Counter
from datetime import datetime
from pathlib import Path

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


RESULTS_DIR = Path(__file__).parent / "results"


def student_folder_name(student):
    return "_".join(student.lower().split())


def result_files(student):
    folder = RESULTS_DIR / student_folder_name(student)
    if not folder.is_dir():
        return []
    return sorted(folder.glob("*.json"))


def load_result(path):
    with open(path) as file:
        return json.load(file)


def saved_students():
    if not RESULTS_DIR.is_dir():
        return []
    students = []
    for folder in sorted(RESULTS_DIR.iterdir()):
        files = sorted(folder.glob("*.json")) if folder.is_dir() else []
        if files:
            students.append(load_result(files[-1])["student"])
    return students


def latest_repertoire_result(student, exam):
    for path in reversed(result_files(student)):
        record = load_result(path)
        if record["exam"] == exam and "repertoire" in record:
            return record
    return None


def get_name():
    students = saved_students()
    if students:
        print("\nSaved students:")
        for num, name in enumerate(students, start=1):
            print(f"{num}. {name}")
        prompt = "\nWho is being assessed today? (number or new name): "
    else:
        prompt = "\nBefore we begin who is being assessed today? "

    choice = input(prompt).strip()
    while not choice or (choice.isdigit() and not 1 <= int(choice) <= len(students)):
        choice = input("Please enter a listed number or a name: ").strip()

    if choice.isdigit():
        return students[int(choice) - 1]

    for name in students:
        if student_folder_name(name) == student_folder_name(choice):
            return name
    return choice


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
    while ready.strip().lower() != "ready":
        ready = input("Type READY to begin: ")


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


def get_title(previous_title):
    if previous_title:
        title = input(f"Title [{previous_title}]: ").strip()
        return title if title else previous_title

    title = input("Title: ").strip()
    while not title:
        title = input("Please enter a title: ").strip()
    return title


def run_repertoire(student, exam):
    pieces = offerings[exam]["repertoire"]
    results = []

    previous = latest_repertoire_result(student, exam)
    previous_titles = {}
    if previous:
        for piece in previous["repertoire"]:
            previous_titles[piece["label"]] = piece["title"]

    print(f"\n--- Repertoire: {len(pieces)} piece(s) ---")
    for num, piece in enumerate(pieces, start=1):
        print(f"\nPiece {num}/{len(pieces)} - {piece['label']}")
        title = get_title(previous_titles.get(piece["label"]))
        memorized = get_yes_no(f"Is {student} performing this from memory? (y/n): ")
        comments = get_comments(title, offerings[exam]["instrument"])
        rating = get_number(f"Rating for {title} (0-10): ", 0, 10)

        results.append({
            "label": piece["label"],
            "title": title,
            "memorized": memorized,
            "memory_earned": piece["memory_points"] if memorized else 0,
            "memory_possible": piece["memory_points"],
            "comments": comments,
            "rating": rating,
            "points_earned": rating / 10 * piece["points"],
            "points_possible": piece["points"],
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

    return total, max_total


def get_standing(percent):
    if percent >= 90:
        return "First Class Honours with Distinction"
    if percent >= 80:
        return "First Class Honours"
    if percent >= 70:
        return "Honours"
    if percent >= 60:
        return "Pass"
    return "Not yet ready"


def print_repertoire_summary(student, exam, results):
    print(f"\n--- Repertoire Results for {student}: {offerings[exam]['name']} ---")

    for piece in results:
        memory = "memorized" if piece["memorized"] else "not memorized"
        print(f"\n{piece['label']}: {piece['title']} ({memory})")
        print(f"   Rating: {piece['rating']:g} / 10  ->  {piece['points_earned']:.2f} / {piece['points_possible']:g} pts")
        if piece["comments"]:
            for comment, count in Counter(piece["comments"]).items():
                print(f"   - {comment} x{count}")
        else:
            print("   - No comments")

    pieces_earned = sum(piece["points_earned"] for piece in results)
    pieces_possible = sum(piece["points_possible"] for piece in results)
    memory_earned = sum(piece["memory_earned"] for piece in results)
    memory_possible = sum(piece["memory_possible"] for piece in results)

    print(f"\nPieces:          {pieces_earned:.2f} / {pieces_possible:g}")
    if memory_possible:
        print(f"Memory:          {memory_earned:g} / {memory_possible:g}")

    return pieces_earned + memory_earned, pieces_possible + memory_possible


def print_final_report(student, earned, possible):
    percent = 100 * earned / possible
    print(f"\n=== Final Report for {student} ===")
    print(f"Estimated mark:  {earned:.2f} / {possible:g} ({percent:.1f}%)")
    print(f"RCM standing:    {get_standing(percent)}")


def save_results(student, exam, exam_type, technical_results, repertoire_results, earned, possible):
    now = datetime.now()
    record = {
        "student": student,
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M"),
        "exam": exam,
        "exam_name": offerings[exam]["name"],
        "exam_type": exam_type,
        "earned": round(earned, 2),
        "possible": possible,
        "percent": round(100 * earned / possible, 1),
        "standing": get_standing(100 * earned / possible),
    }

    if technical_results is not None:
        record["technical"] = {}
        for section, score in technical_results.items():
            current = offerings[exam]["sections"][section]
            record["technical"][section] = {
                "earned": round(score, 2),
                "possible": round(current["Weight"] * len(current["items"]), 2),
            }

    if repertoire_results is not None:
        record["repertoire"] = repertoire_results

    folder = RESULTS_DIR / student_folder_name(student)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{now.strftime('%Y-%m-%d_%H%M')}.json"
    with open(path, "w") as file:
        json.dump(record, file, indent=2)

    print(f"\nResults saved to {path.relative_to(Path(__file__).parent)}")


if __name__ == "__main__":
    print("Hello instructor! \nThanks for using this project to assess your student's readiness for their RCM examination. ")
    student = get_name()
    save = get_yes_no(f"Save {student}'s results on this computer? (y/n): ")
    exam_type = choose_exam_type(student)
    exam = choose_exam(student)

    earned = 0
    possible = 0
    technical_results = None
    repertoire_results = None

    if exam_type in ("technical", "both"):
        preview_exam(exam)
        technical_results = run_exam(exam)
        tech_earned, tech_possible = print_summary(student, exam, technical_results)
        earned += tech_earned
        possible += tech_possible

    if exam_type in ("repertoire", "both"):
        repertoire_results = run_repertoire(student, exam)
        rep_earned, rep_possible = print_repertoire_summary(student, exam, repertoire_results)
        earned += rep_earned
        possible += rep_possible
        print_final_report(student, earned, possible)

    if save:
        save_results(student, exam, exam_type, technical_results, repertoire_results, earned, possible)
    else:
        print("\nResults not saved")
