# level_0_non_tech/case_2_greeting_bot/tests.py

from main import make_greeting


def test_default_greeting():
    assert make_greeting("Budi") == "Selamat pagi, Budi!"


def test_custom_greeting():
    assert make_greeting("Sari", "sore") == "Selamat sore, Sari!"