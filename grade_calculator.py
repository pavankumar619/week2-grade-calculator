# Student Grade Calculator
# Week 2 Project - Control Flow & Data Structures
# Author: Your Name Here
# I am building this program to calculate student grades,
# display statistics, search for students, and save results to a file.


# ============================================================
# STEP 2: I am defining my grading system here
# ============================================================

def calculate_grade(average):
    """I use this function to calculate the grade based on average marks"""
    # I am using if/elif/else to check which grade range the average falls into
    if average >= 90:
        return 'A', 'Excellent! Keep up the great work!'
    elif average >= 80:
        return 'B', 'Very Good! You\'re doing well.'
    elif average >= 70:
        return 'C', 'Good. Room for improvement.'
    elif average >= 60:
        return 'D', 'Needs Improvement. Please study more.'
    else:
        return 'F', 'Failed. Please seek help from teacher.'


# ============================================================
# STEP 3: I am creating a helper function to validate numbers
# ============================================================

def get_valid_number(prompt, min_val=0, max_val=100):
    """I use this function to keep asking until I get a valid number"""
    # I am using a while loop so it keeps asking until the input is correct
    while True:
        try:
            value = float(input(prompt))
            # I am checking if the value is within the allowed range
            if min_val <= value <= max_val:
                return value
            else:
                print(f"Please enter a number between {min_val} and {max_val}")
        except ValueError:
            # I am handling the case where the user types letters instead of numbers
            print("Invalid input! Please enter a number.")


# ============================================================
# STEP 7a: I am adding a search feature to find students
# ============================================================

def search_student(student_names, student_results):
    """I use this function to search for a student by name"""
    query = input("\nEnter student name to search: ").strip().lower()
    found = False

    # I am looping through all student names to find a match
    for i in range(len(student_names)):
        if query in student_names[i].lower():
            print(f"\n--- Result for {student_names[i]} ---")
            print(f"Average : {student_results[i]['average']:.1f}")
            print(f"Grade   : {student_results[i]['grade']}")
            print(f"Comment : {student_results[i]['comment']}")
            found = True

    # I am informing the user if no matching student was found
    if not found:
        print("No student found with that name.")


# ============================================================
# STEP 7b: I am adding a feature to save my results to a file
# ============================================================

def save_results(student_names, student_marks, student_results, num_students):
    """I use this function to save all results to a text file"""
    try:
        with open("results_sample.txt", "w") as f:
            f.write("STUDENT GRADE CALCULATOR - RESULTS\n")
            f.write("=" * 50 + "\n\n")

            # I am writing each student's data into the file one by one
            for i in range(num_students):
                f.write(f"Name    : {student_names[i]}\n")
                f.write(f"Math    : {student_marks[i][0]:.1f}\n")
                f.write(f"Science : {student_marks[i][1]:.1f}\n")
                f.write(f"English : {student_marks[i][2]:.1f}\n")
                f.write(f"Average : {student_results[i]['average']:.1f}\n")
                f.write(f"Grade   : {student_results[i]['grade']}\n")
                f.write(f"Comment : {student_results[i]['comment']}\n")
                f.write("-" * 40 + "\n")

            # I am calculating the class average and writing it at the bottom
            averages = [result['average'] for result in student_results]
            class_avg = sum(averages) / len(averages)
            f.write(f"\nClass Average : {class_avg:.1f}\n")

        print("Results saved to results_sample.txt")

    except IOError:
        # I am handling any errors that happen while writing the file
        print("Error! Could not save results to file.")


# ============================================================
# STEP 7c: I am creating a menu so the user can choose what to do
# ============================================================

def show_menu():
    """I use this function to display the main menu and get the user's choice"""
    print("\n" + "=" * 50)
    print("               MAIN MENU")
    print("=" * 50)
    print("1. Enter student data")
    print("2. View results")
    print("3. Search for a student")
    print("4. Save results to file")
    print("5. Exit")
    print("=" * 50)
    return input("Choose option (1-5): ").strip()


# ============================================================
# MAIN FUNCTION - This is where I run my entire program
# ============================================================

def main():
    print("=" * 50)
    print("      STUDENT GRADE CALCULATOR")
    print("=" * 50)
    print()

    # I am creating empty lists to store all my student data
    student_names = []
    student_marks = []    # I will store each student's 3 subject marks here as a list
    student_results = []  # I will store each student's average, grade, and comment here
    num_students = 0

    # --------------------------------------------------------
    # STEP 7c: I am running my menu in a loop so the user
    #          can keep performing actions until they exit
    # --------------------------------------------------------
    while True:
        choice = show_menu()

        # --------------------------------------------------------
        # Option 1: I am collecting student data here
        # --------------------------------------------------------
        if choice == '1':

            # STEP 3: I am asking how many students and validating the input
            while True:
                try:
                    num_students = int(input("\nEnter number of students: "))
                    if num_students > 0:
                        break
                    else:
                        print("Please enter a positive number!")
                except ValueError:
                    print("Invalid input! Please enter a whole number.")

            # I am resetting my lists so old data does not mix with new data
            student_names = []
            student_marks = []
            student_results = []

            # STEP 4: I am using a for loop to collect data for each student
            for i in range(num_students):
                print(f"\n=== STUDENT {i + 1} ===")

                # I am getting the student's name and making sure it is not empty
                name = input("Student name: ")
                while name.strip() == "":
                    print("Name cannot be empty!")
                    name = input("Student name: ")
                student_names.append(name)

                # I am getting marks for all 3 subjects using my validation function
                print("Enter marks (0-100):")
                math    = get_valid_number("Math: ")
                science = get_valid_number("Science: ")
                english = get_valid_number("English: ")

                # I am storing all 3 marks together as a list inside my marks list
                student_marks.append([math, science, english])

                # STEP 5: I am calculating the average of the 3 subject marks
                average = (math + science + english) / 3

                # I am calling my function to get the grade and comment
                grade, comment = calculate_grade(average)

                # I am storing the results as a dictionary so I can access them by name
                student_results.append({
                    'average': average,
                    'grade'  : grade,
                    'comment': comment
                })

            print("\nData collected successfully!")

        # --------------------------------------------------------
        # Option 2: I am displaying the results and statistics here
        # --------------------------------------------------------
        elif choice == '2':

            # I am checking if any data has been entered before I try to display it
            if num_students == 0:
                print("\nNo data yet. Please enter student data first (Option 1).")

            else:
                # STEP 6: I am printing my results in a formatted table
                print("\n" + "=" * 65)
                print("                    RESULTS SUMMARY")
                print("=" * 65)
                print(f"{'Name':<20} | {'Math':>5} | {'Sci':>5} | {'Eng':>5} | {'Avg':>5} | {'Grade':^5}")
                print("-" * 65)

                # I am looping through each student and printing their row in the table
                for i in range(num_students):
                    name    = student_names[i]
                    math    = student_marks[i][0]
                    science = student_marks[i][1]
                    english = student_marks[i][2]
                    avg     = student_results[i]['average']
                    grade   = student_results[i]['grade']

                    print(f"{name:<20} | {math:>5.1f} | {science:>5.1f} | {english:>5.1f} | {avg:>5.1f} | {grade:^5}")

                # I am printing a personalized comment for each student below the table
                print("\n--- Comments ---")
                for i in range(num_students):
                    print(f"{student_names[i]}: {student_results[i]['comment']}")

                # STEP 5: I am calculating the class statistics from my results list
                averages  = [result['average'] for result in student_results]
                class_avg = sum(averages) / len(averages)
                max_avg   = max(averages)
                min_avg   = min(averages)
                max_index = averages.index(max_avg)
                min_index = averages.index(min_avg)

                # I am counting how many students received each grade
                grade_counts = {}
                for result in student_results:
                    grade = result['grade']
                    if grade in grade_counts:
                        grade_counts[grade] += 1
                    else:
                        grade_counts[grade] = 1

                # I am displaying all the class statistics in a clean format
                print("\n" + "=" * 50)
                print("          CLASS STATISTICS")
                print("=" * 50)
                print(f"Total Students  : {num_students}")
                print(f"Class Average   : {class_avg:.1f}")
                print(f"Highest Average : {max_avg:.1f} ({student_names[max_index]})")
                print(f"Lowest Average  : {min_avg:.1f} ({student_names[min_index]})")
                print(f"Grade Breakdown : ", end="")
                for grade in sorted(grade_counts):
                    print(f"{grade}: {grade_counts[grade]}  ", end="")
                print()

        # --------------------------------------------------------
        # Option 3: I am calling my search function here
        # --------------------------------------------------------
        elif choice == '3':
            # I am making sure data exists before I try to search
            if num_students == 0:
                print("\nNo data yet. Please enter student data first (Option 1).")
            else:
                search_student(student_names, student_results)

        # --------------------------------------------------------
        # Option 4: I am calling my save function here
        # --------------------------------------------------------
        elif choice == '4':
            # I am making sure data exists before I try to save
            if num_students == 0:
                print("\nNo data yet. Please enter student data first (Option 1).")
            else:
                save_results(student_names, student_marks, student_results, num_students)

        # --------------------------------------------------------
        # Option 5: I am exiting the program here
        # --------------------------------------------------------
        elif choice == '5':
            print("\n" + "=" * 50)
            print("Thank you for using the Grade Calculator!")
            print("=" * 50)
            break

        else:
            # I am handling the case where the user enters an invalid menu option
            print("Invalid choice! Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()