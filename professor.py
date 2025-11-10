import random


def main():
    level = get_level()  # Get a valid level (1, 2, or 3)
    score = 0  # Initialize the score

    # Generate and evaluate 10 math problems
    for _ in range(10):
        x = generate_integer(level)
        y = generate_integer(level)
        correct_answer = x + y

        # Allow up to three tries per problem
        for attempt in range(3):
            try:
                answer = int(input(f"{x} + {y} = "))
                if answer == correct_answer:
                    score += 1
                    break
                else:
                    print("EEE")
            except ValueError:
                print("EEE")

            # After three incorrect attempts, show the correct answer
            if attempt == 2:
                print(f"{x} + {y} = {correct_answer}")

    # Output the user's score
    print(f"Score: {score}")


def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if level in [1, 2, 3]:
                return level
        except ValueError:
            pass  # Prompt again if input is invalid


def generate_integer(level):
    if level == 1:
        return random.randint(0, 9)  # Single-digit numbers
    elif level == 2:
        return random.randint(10, 99)  # Two-digit numbers
    elif level == 3:
        return random.randint(100, 999)  # Three-digit numbers
    else:
        raise ValueError("Invalid level")  # Raise an exception for invalid levels


if __name__ == "__main__":
    main()