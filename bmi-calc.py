def calculate_bmi(weight_kg, height_cm):
    """Calculate BMI from weight in kilograms and height in centimeters."""
    if weight_kg <= 0 or height_cm <= 0:
        raise ValueError("Weight and height must be greater than zero.")

    height_m = height_cm / 100
    return weight_kg / (height_m ** 2)


def bmi_category(bmi):
    """Return the BMI category based on standard thresholds."""
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25:
        return "Healthy weight"
    if bmi < 30:
        return "Overweight"
    return "Obesity"


def main():
    print("BMI Calculator")
    print("=" * 20)

    try:
        weight = float(input("Enter your weight in kilograms: "))
        height = float(input("Enter your height in centimeters: "))

        bmi = calculate_bmi(weight, height)
        category = bmi_category(bmi)

        print(f"\nYour BMI is: {bmi:.2f}")
        print(f"Category: {category}")
    except ValueError as exc:
        print(f"Invalid input: {exc}")


if __name__ == "__main__":
    main()
