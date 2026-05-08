"""
Rachel Price
IS 303 - A02

Fitness Advisor
This program recommends an exercise plan based on fitness level and goals.

Inputs:
- Customer name (string)
- Fitness level (beginner, intermediate, advanced) (string)
- Fitness goal - weight loss, strength, endurance (string)


Processes:
- Validate fitness level (must be beginner, intermediate, or advanced)
- Validate goal (must be weight loss, strength, or endurance)
- Match fitness level 
- Match goal within each fitness level
- Select the appropriate exercise plan based on the combination

Outputs:
- Print customers name, goal weight loss, strength, endurance 
- Print recommended exercise plan based on fitness level and goals
- Print error message if any input is invalid


"""

name = input("Enter your name: ")
fitness_level = input("Enter your fitness level (beginner, intermediate, advanced): ").strip().lower()
goal = input("Enter your goal (weight loss, strength, endurance): ").strip().lower()

print(f"{name}'s Recommended Exercise Plan for {goal}:")

# Beginner
if fitness_level == "beginner":
    if goal == "weight loss":
        print("Plan: Beginner Weight Loss")
        print("- 3 days/week")
        print("- 20 min brisk walking")
        print("- 10 bodyweight squats")
        print("- 10 modified push-ups")
        print("- 15 min light stretching")
    elif goal == "strength":
        print("Plan: Beginner Strength")
        print("- 3 days/week")
        print("- 3 sets of 8 bodyweight squats")
        print("- 3 sets of 8 modified push-ups")
        print("- 3 sets of 8 dumbbell curls (5-10 lbs)")
        print("- Rest 90 seconds between sets")
    elif goal == "endurance":
        print("Plan: Beginner Endurance")
        print("- 3 days/week")
        print("- 15 min light jog or walk/run intervals")
        print("- 10 min cycling")
        print("- Increase duration by 5 min each week")
    else:
        print("Invalid goal. Please enter: weight loss, strength, or endurance.")

# Intermediate
elif fitness_level == "intermediate":
    if goal == "weight loss":
        print("Plan: Intermediate Weight Loss")
        print("- 4 days/week")
        print("- 30 min cardio (jogging or cycling)")
        print("- 15 lunges each leg")
        print("- 20 push-ups")
        print("- 1 min plank")
    elif goal == "strength":
        print("Plan: Intermediate Strength")
        print("- 4 days/week")
        print("- 4 sets of 10 barbell squats (moderate weight)")
        print("- 4 sets of 10 bench press")
        print("- 4 sets of 10 bent-over rows")
        print("- Rest 60-90 seconds between sets")
    elif goal == "endurance":
        print("Plan: Intermediate Endurance")
        print("- 4 days/week")
        print("- 30 min continuous jog")
        print("- 20 min cycling at moderate pace")
        print("- 1 day of interval training (sprint 1 min, walk 2 min x 8)")
    else:
        print("Invalid goal. Please enter: weight loss, strength, or endurance.")

# Advanced
elif fitness_level == "advanced":
    if goal == "weight loss":
        print("Plan: Advanced Weight Loss")
        print("- 5 days/week")
        print("- 45 min HIIT or circuit training")
        print("- 25 push-ups, 25 burpees, 25 jump squats")
        print("- 2 min plank hold")
        print("- 10 min cool-down stretch")
    elif goal == "strength":
        print("Plan: Advanced Strength")
        print("- 5 days/week (split: upper/lower)")
        print("- 5 sets of 5 heavy deadlifts")
        print("- 5 sets of 5 heavy bench press")
        print("- 5 sets of 5 weighted pull-ups")
        print("- Rest 2-3 minutes between sets")
    elif goal == "endurance":
        print("Plan: Advanced Endurance")
        print("- 5 days/week")
        print("- 60 min long run (2 days)")
        print("- 45 min tempo run (1 day)")
        print("- 30 min interval sprints (1 day)")
        print("- 45 min cross-training: swim or cycle (1 day)")
    else:
        print("Invalid goal. Please enter: weight loss, strength, or endurance.")

# Invalid fitness level
else:
    print("Invalid fitness level. Please enter: beginner, intermediate, or advanced.")