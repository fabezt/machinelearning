import json

with open("combination.json", "r") as f:
    combination_data = json.load(f)

previous_guesses = []


def reset_guesses():
    global previous_guesses
    previous_guesses = []
    with open("previous_guesses.json", "w") as f:
        json.dump(previous_guesses, f)
    print("Previous guesses have been reset.")


def main_guess():
    global previous_guesses
    global weight_ascending
    global weight_descending
    global weight_odd
    global weight_even

    weight_ascending = 0
    weight_descending = 0
    weight_odd = 0
    weight_even = 0

    try:
        print("You wanna reset the previous guesses? (y/n)")
        reset_input = input().lower()
        if reset_input == "y":
            reset_guesses()
            return
    except:
        pass

    try:
        with open("previous_guesses.json", "r") as f:
            previous_guesses = json.load(f)
    except FileNotFoundError:
        previous_guesses = []

    user_input = int(input("Think about a number between 1 and 10: "))
    previous_guesses.append(user_input)

    print("Previous guesses:", previous_guesses)

    try:
        if user_input % 2 == 0:
            print("Your number is even.")
            weight_even += 1
        else:
            print("Your number is odd.")
            weight_odd += 1

        if 1 <= user_input <= 5:
            print("Your number is in the range of 1 to 5.")
            weight_ascending += 1
        elif 6 <= user_input <= 10:
            print("Your number is in the range of 6 to 10.")
            weight_descending += 1
    except:
        pass

    try:
        if previous_guesses[-1] < previous_guesses[-2]:
            print("Your number is smaller than the previous guess.")
            weight_ascending += 1
        elif previous_guesses[-1] > previous_guesses[-2]:
            print("Your number is larger than the previous guess.")
            weight_descending += 1
        elif previous_guesses[-1] == previous_guesses[-2]:
            print("Your number is the same as the previous guess.")
            print(f"So my guess for your next number is {previous_guesses[-1]}!")
    except IndexError:
        pass

    known_combinations = combination_data.get("combinations", [])
    for combo in known_combinations:
        if previous_guesses == combo.get("number_sequence", []):
            print(f"Your sequence matches the '{combo['name']}' combination!")
            break
    else:
        print("Your sequence does not match any known combination yet.")

    with open("previous_guesses.json", "w") as f:
        json.dump(previous_guesses, f)


if __name__ == "__main__":
    main_guess()
