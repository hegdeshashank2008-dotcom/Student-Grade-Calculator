#Author: Shashank Hegde
#Institute: Moodlakatte Institute of Technology, Kundapura

import matplotlib.pyplot as plt
import matplotlib

matplotlib.use("Agg")  


def get_valid_marks(subject):
    """Take marks input for a subject with validation (0-100)."""
    while True:
        try:
            marks = float(input(f"Enter marks for {subject} (out of 100): "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("Marks must be between 0 and 100. Try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def calculate_grade(percentage):
    """Return grade based on percentage."""
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


def get_pass_fail(subject_marks, pass_mark=33):
    """Return Pass/Fail based on minimum passing mark per subject."""
    failed_subjects = [sub for sub, mark in subject_marks.items() if mark < pass_mark]
    if failed_subjects:
        return "FAIL", failed_subjects
    return "PASS", []


def process_student():
    """Collect data for one student and return a results dictionary."""
    print("\n----- New Student -----")
    name = input("Enter student name: ").strip()
    roll_no = input("Enter roll number: ").strip()

    while True:
        try:
            num_subjects = int(input("Enter number of subjects: "))
            if num_subjects > 0:
                break
            print("Number of subjects must be greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")

    subject_marks = {}
    for i in range(num_subjects):
        subject_name = input(f"Enter name of subject {i + 1}: ").strip()
        marks = get_valid_marks(subject_name)
        subject_marks[subject_name] = marks

    total = sum(subject_marks.values())
    percentage = total / num_subjects
    grade = calculate_grade(percentage)
    status, failed_subjects = get_pass_fail(subject_marks)

    highest_subject = max(subject_marks, key=subject_marks.get)
    lowest_subject = min(subject_marks, key=subject_marks.get)

    result = {
        "name": name,
        "roll_no": roll_no,
        "subject_marks": subject_marks,
        "total": total,
        "percentage": percentage,
        "grade": grade,
        "status": status,
        "failed_subjects": failed_subjects,
        "highest_subject": highest_subject,
        "lowest_subject": lowest_subject,
    }
    return result


def display_result(result):
    """Print a clean summary for one student."""
    print("\n========== RESULT SUMMARY ==========")
    print(f"Name         : {result['name']}")
    print(f"Roll No      : {result['roll_no']}")
    print("Subject Marks:")
    for subject, marks in result["subject_marks"].items():
        print(f"   {subject:<15}: {marks}")
    print(f"Total Marks  : {result['total']}")
    print(f"Percentage   : {result['percentage']:.2f}%")
    print(f"Grade        : {result['grade']}")
    print(f"Status       : {result['status']}")
    if result["failed_subjects"]:
        print(f"Failed In    : {', '.join(result['failed_subjects'])}")
    print(f"Highest Score: {result['highest_subject']} ({result['subject_marks'][result['highest_subject']]})")
    print(f"Lowest Score : {result['lowest_subject']} ({result['subject_marks'][result['lowest_subject']]})")
    print("=====================================\n")


def save_result_to_file(result, filename="results.txt"):
    """Append result to a text file."""
    with open(filename, "a") as f:
        f.write("========== RESULT SUMMARY ==========\n")
        f.write(f"Name         : {result['name']}\n")
        f.write(f"Roll No      : {result['roll_no']}\n")
        f.write("Subject Marks:\n")
        for subject, marks in result["subject_marks"].items():
            f.write(f"   {subject}: {marks}\n")
        f.write(f"Total Marks  : {result['total']}\n")
        f.write(f"Percentage   : {result['percentage']:.2f}%\n")
        f.write(f"Grade        : {result['grade']}\n")
        f.write(f"Status       : {result['status']}\n")
        if result["failed_subjects"]:
            f.write(f"Failed In    : {', '.join(result['failed_subjects'])}\n")
        f.write(f"Highest Score: {result['highest_subject']} ({result['subject_marks'][result['highest_subject']]})\n")
        f.write(f"Lowest Score : {result['lowest_subject']} ({result['subject_marks'][result['lowest_subject']]})\n")
        f.write("=====================================\n\n")


def plot_result(result, pass_mark=33):
    """Create and save a bar chart (marks per subject) + donut chart (grade) for a student."""
    subjects = list(result["subject_marks"].keys())
    marks = list(result["subject_marks"].values())
    colors = ["#4CAF50" if m >= pass_mark else "#E53935" for m in marks]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5))
    fig.suptitle(f"{result['name'] or 'Student'} — Grade Report", fontsize=14, fontweight="bold")

  
    bars = ax1.bar(subjects, marks, color=colors)
    ax1.axhline(y=pass_mark, color="orange", linestyle="--", linewidth=1.5, label=f"Pass mark ({pass_mark})")
    ax1.set_ylim(0, 100)
    ax1.set_ylabel("Marks")
    ax1.set_title("Subject-wise Marks")
    ax1.legend(loc="upper right", fontsize=8)
    ax1.tick_params(axis="x", rotation=30)
    for bar, mark in zip(bars, marks):
        ax1.text(bar.get_x() + bar.get_width() / 2, mark + 1.5, str(mark),
                  ha="center", fontsize=8)

    
    pct = result["percentage"]
    remaining = max(0, 100 - pct)
    donut_colors = ["#42A5F5", "#2c2c2c"]
    ax2.pie(
        [pct, remaining],
        colors=donut_colors,
        startangle=90,
        counterclock=False,
        wedgeprops=dict(width=0.35, edgecolor="white"),
    )
    ax2.set_title(f"Overall Percentage — Grade {result['grade']}")
    ax2.text(0, 0, f"{pct:.1f}%\n{result['status']}", ha="center", va="center",
              fontsize=14, fontweight="bold")

    plt.tight_layout()

    safe_name = (result["name"] or "student").replace(" ", "_")
    filename = f"{safe_name}_report.png"
    plt.savefig(filename, dpi=150)
    plt.close(fig)
    print(f"Chart saved as: {filename}")
    return filename


def main():
    print("📊 Welcome to the Student Grade Calculator 📊")

    while True:
        result = process_student()
        display_result(result)
        save_result_to_file(result)
        plot_result(result)

        again = input("Do you want to add another student? (y/n): ").strip().lower()
        if again != "y":
            break

    print("\nAll results have been saved to 'results.txt'. Goodbye!")


if __name__ == "__main__":
    main()