# level_1_associate_junior/case_2_bmi_converter/main.py

def calculate_bmi(weight_kg, height_m):
    return weight_kg / (height_m ** 2)


def classify_bmi(bmi):
    if bmi < 18.5:
        return "underweight"
    if bmi < 25:
        return "normal"
    if bmi < 30:
        return "overweight"
    return "obese"


def get_bmi_report(weight_kg, height_m):
    bmi = calculate_bmi(weight_kg, height_m)
    return {
        "bmi": round(bmi, 2),
        "category": classify_bmi(bmi),
    }


if __name__ == "__main__":
    print(get_bmi_report(70, 1.75))