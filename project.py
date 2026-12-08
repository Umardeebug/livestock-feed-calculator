import sys

def main():
    print("Welcome to the Livestock Feed Calculator")
    animal = input("Animal Type (cattle/goat/sheep): ").strip().lower()

    if animal not in ["cattle", "goat", "sheep"]:
        sys.exit("Invalid animal type. Please run again and choose cattle, goat, or sheep.")

    weight_str = input("Animal Weight (kg): ").strip()

    # 1. Validate the weight
    try:
        weight = parse_weight(weight_str)
    except ValueError:
        sys.exit("Invalid weight. Please enter a valid positive number.")

    # 2. Calculate the daily feed
    feed_amount = calculate_feed(weight, animal)

    # 3. Generate the formatted report
    report = format_report(animal, weight, feed_amount)

    print("\n" + report)


def parse_weight(weight_str):
    weight = float(weight_str)
    if weight <= 0:
        raise ValueError("Weight must be strictly positive.")
    return weight


def calculate_feed(weight, animal_type):
    # Standard daily dry matter intake estimations
    if animal_type == "cattle":
        # 3% of body weight
        return round(weight * 0.03, 2)
    elif animal_type == "goat":
        # 3% of body weight
        return round(weight * 0.03, 2)
    elif animal_type == "sheep":
        # 2.5% of body weight
        return round(weight * 0.025, 2)
    else:
        raise ValueError("Unknown animal type.")


def format_report(animal_type, weight, feed_amount):
    return (
        f"=== ARCN Livestock Clinic Report ===\n"
        f"Species: {animal_type.capitalize()}\n"
        f"Body Weight: {weight} kg\n"
        f"Daily Feed Requirement: {feed_amount} kg\n"
        f"===================================="
    )


if __name__ == "__main__":
    main()
