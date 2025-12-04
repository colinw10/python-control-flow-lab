# Exercise 1
def check_letter():
    letter = input("Enter a letter (a-z): ").strip()

    if len(letter) != 1 or not letter.isalpha():
        print("Invalid input. Please enter a single letter.")
        return

    vowels = "aeiou"
    if letter.lower() in vowels:
        print(f"The letter {letter} is a vowel.")
    else:
        print(f"The letter {letter} is a consonant.")

check_letter()

# Exercise 2
def check_voting_eligibility():
    age_input = input("Please enter your age: ")

    if not age_input.isdigit():
        print("Invalid age. Please enter a valid number.")
        return

    age = int(age_input)

    if age < 0:
        print("Age cannot be negative.")
        return

    voting_age = 18

    if age >= voting_age:
        print("You are eligible to vote!")
    else:
        print("You are not old enough to vote.")

check_voting_eligibility()

# Exercise 3
def calculate_dog_years():
    age_input = input("Input a dog's age: ")

    if not age_input.isdigit():
        print("Invalid age. Please enter a number.")
        return

    age = int(age_input)

    if age < 0:
        print("Age cannot be negative.")
        return

    if age <= 2:
        dog_years = age * 10
    else:
        dog_years = 20 + (age - 2) * 7

    print(f"The dog's age in dog years is {dog_years}.")

calculate_dog_years()

# Exercise 4
def weather_advice():
    cold = input("Is it cold? (yes/no): ").strip().lower()
    rain = input("Is it raining? (yes/no): ").strip().lower()

    is_cold = cold == "yes"
    is_raining = rain == "yes"

    if is_cold and is_raining:
        print("Wear a waterproof coat.")
    elif is_cold and not is_raining:
        print("Wear a warm coat.")
    elif not is_cold and is_raining:
        print("Carry an umbrella.")
    else:
        print("Wear light clothing.")

weather_advice()

# Exercise 5
def determine_season():
    month = input("Enter the month of the year (Jan - Dec): ").strip().title()
    day_input = input("Enter the day of the month: ")

    if not day_input.isdigit():
        print("Invalid day.")
        return

    day = int(day_input)

    winter = ("Dec", "Jan", "Feb", "Mar")
    spring = ("Mar", "Apr", "May", "Jun")
    summer = ("Jun", "Jul", "Aug", "Sep")
    fall   = ("Sep", "Oct", "Nov", "Dec")

    season = None

    if month in winter:
        season = "Winter"
    if month in spring:
        season = "Spring"
    if month in summer:
        season = "Summer"
    if month in fall:
        season = "Fall"

    if month == "Mar" and day >= 20:
        season = "Spring"
    if month == "Jun" and day >= 21:
        season = "Summer"
    if month == "Sep" and day >= 22:
        season = "Fall"
    if month == "Dec" and day >= 21:
        season = "Winter"

    print(f"{month} {day} is in {season}.")

determine_season()



