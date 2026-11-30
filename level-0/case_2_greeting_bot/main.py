# level_0_non_tech/case_2_greeting_bot/main.py

def make_greeting(name, time_of_day="pagi"):
    return f"Selamat {time_of_day}, {name}!"


if __name__ == "__main__":
    print(make_greeting("Budi"))
    print(make_greeting("Sari", "sore"))