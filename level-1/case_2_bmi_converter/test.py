# level_1_associate_junior/case_2_bmi_converter/tests.py

from main import calculate_bmi, classify_bmi, get_bmi_report


def test_calculate_bmi():
    assert round(calculate_bmi(70, 1.75), 2) == 22.86


def test_classify_normal():
    assert classify_bmi(22) == "normal"


def test_report_structure():
    report = get_bmi_report(70, 1.75)
    assert "bmi" in report
    assert "category" in report