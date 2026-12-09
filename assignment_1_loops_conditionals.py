"""SCPPE20 Assignment 1: Loops and Conditionals

Eight beginner-friendly Python exercises covering loops and conditionals.
Run this file and choose a question from the menu.
"""


def get_float(prompt):
    """Prompt until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_integer(prompt):
    """Prompt until the user enters a valid integer."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def question_1_number_classification():
    """Classify numbers until -1 is entered, then display the totals."""
    positive_count = 0
    negative_count = 0
    zero_count = 0

    print("\nQUESTION 1: NUMBER CLASSIFICATION")
    print("Enter -1 to finish.")

    while True:
        number = get_float("Enter a number: ")

        if number == -1:
            break
        elif number > 0:
            print("Positive")
            positive_count += 1
        elif number < 0:
            print("Negative")
            negative_count += 1
        else:
            print("Zero")
            zero_count += 1

    print("\nNumber classification summary:")
    print(f"Positive numbers: {positive_count}")
    print(f"Negative numbers: {negative_count}")
    print(f"Zeros: {zero_count}")


def question_2_multiplication_table():
    """Print the multiplication table for a number between 1 and 10."""
    print("\nQUESTION 2: MULTIPLICATION TABLE")
    number = get_integer("Enter a number between 1 and 10: ")

    if number < 1 or number > 10:
        print("Error: Please enter a number between 1 and 10.")
    else:
        for multiplier in range(1, 11):
            print(f"{number} x {multiplier} = {number * multiplier}")


def question_3_fizzbuzz():
    """Print FizzBuzz results for the numbers 1 through 50."""
    print("\nQUESTION 3: FIZZBUZZ VARIANT")

    for number in range(1, 51):
        if number % 3 == 0 and number % 5 == 0:
            print("FizzBuzz")
        elif number % 3 == 0:
            print("Fizz")
        elif number % 5 == 0:
            print("Buzz")
        else:
            print(number)


def question_4_pattern_printing():
    """Print a five-row triangle using nested loops."""
    print("\nQUESTION 4: PATTERN PRINTING")
    number_of_rows = 5

    for row in range(1, number_of_rows + 1):
        for column in range(row):
            print("*", end="")
        print()


def question_5_grade_classification():
    """Classify a mark according to the assignment's grade boundaries."""
    print("\nQUESTION 5: GRADE CLASSIFICATION")
    mark = get_float("Enter a mark between 0 and 100: ")

    if mark < 0 or mark > 100:
        print("Error: The mark must be between 0 and 100.")
    elif mark >= 75:
        print("Distinction")
    elif mark >= 60:
        print("Credit")
    elif mark >= 50:
        print("Pass")
    else:
        print("Fail")


def question_6_sum_of_valid_numbers():
    """Add positive integers until 0 is entered; ignore negative integers."""
    print("\nQUESTION 6: SUM OF VALID NUMBERS")
    print("Enter 0 to finish. Negative numbers will be ignored.")

    positive_total = 0

    while True:
        number = get_integer("Enter an integer: ")

        if number == 0:
            break
        elif number > 0:
            positive_total += number

    print(f"Sum of positive numbers: {positive_total}")


def question_7_prime_number_checker():
    """Check whether an integer greater than 1 is a prime number."""
    print("\nQUESTION 7: PRIME NUMBER CHECKER")
    number = get_integer("Enter a positive integer greater than 1: ")

    if number <= 1:
        print("Error: Please enter an integer greater than 1.")
        return

    is_prime = True
    divisor = 2

    while divisor < number:
        if number % divisor == 0:
            is_prime = False
            break
        divisor += 1

    if is_prime:
        print("Prime number")
    else:
        print("Not a prime number")


def question_8_guess_the_number():
    """Keep asking for guesses until the hard-coded secret number is found."""
    print("\nQUESTION 8: GUESS THE NUMBER GAME")
    secret_number = 7

    while True:
        guess = get_integer("Guess the secret number: ")

        if guess > secret_number:
            print("Too high")
        elif guess < secret_number:
            print("Too low")
        else:
            print("Correct!")
            break


def display_menu():
    """Display the available exercises."""
    print("\n========================================")
    print("SCPPE20: LOOPS AND CONDITIONALS")
    print("========================================")
    print("1. Number Classification")
    print("2. Multiplication Table")
    print("3. FizzBuzz Variant")
    print("4. Pattern Printing")
    print("5. Grade Classification")
    print("6. Sum of Valid Numbers")
    print("7. Prime Number Checker")
    print("8. Guess the Number Game")
    print("0. Exit")


def main():
    """Run the selected exercise until the user chooses to exit."""
    exercises = {
        "1": question_1_number_classification,
        "2": question_2_multiplication_table,
        "3": question_3_fizzbuzz,
        "4": question_4_pattern_printing,
        "5": question_5_grade_classification,
        "6": question_6_sum_of_valid_numbers,
        "7": question_7_prime_number_checker,
        "8": question_8_guess_the_number,
    }

    while True:
        display_menu()
        choice = input("Choose a question (0-8): ").strip()

        if choice == "0":
            print("Program ended. Goodbye!")
            break
        elif choice in exercises:
            exercises[choice]()
        else:
            print("Invalid choice. Please select a number from 0 to 8.")


if __name__ == "__main__":
    main()
