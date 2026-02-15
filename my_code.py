
from datetime import datetime
import random
import re
from datetime import datetime, timedelta




# Завдання 1

def get_days_from_today (date):
    try:
        choose_date = datetime.strptime(date,"%Y-%m-%d").date()
        today_date = datetime.today().date()
        delta = today_date - choose_date
        return delta.days
    except ValueError:
        print("Invalid date or format. Please use YYYY-MM-DD.")
        return None
    
print(get_days_from_today("2020-10-09"))
print(get_days_from_today("2030-10-09"))


# Завдання 2 

def get_numbers_ticket (min, max, quantity):
    
    if min > max or quantity > (max - min + 1) or quantity <=0:
        return []
    
    numbers = random.sample(range(min, max +1), quantity)
    numbers.sort()
    return numbers

print((get_numbers_ticket(1,36,5)))


# Завдання 3

def normalize_phone(phone_number):
    clean = re.sub(r"[^\d+]", "", phone_number)
    
    if clean.startswith("+"):
        return clean
    
    if clean.startswith("380"):
        return "+" + clean
    
    return "+38" + clean
    
numbers = [ "+38(050)123-32-34",
            "0503451234",
            "(050)8889900",
            "38050-111-22-22",
            "38050 111 22 11   "
]
for num in numbers:
     print(normalize_phone(num))


# Завдання 4


def get_upcoming_birthdays(users):
    today = datetime.today().date()
    upcoming = []

    for user in users:
        birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()

        # день народження у цьому році
        birthday_this_year = birthday.replace(year=today.year)

        # якщо вже був - беремо наступний рік
        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)

        # різниця у днях
        delta_days = (birthday_this_year - today).days

        # перевірка чи у межах 7 днів
        if 0 <= delta_days <= 7:
            congrat_date = birthday_this_year

            # якщо вихідний - перенос на понеділок
            if congrat_date.weekday() == 5:   # субота
                congrat_date += timedelta(days=2)
            elif congrat_date.weekday() == 6: # неділя
                congrat_date += timedelta(days=1)

            # додаємо у список
            upcoming.append({
                "name": user["name"],
                "congratulations_date": congrat_date.strftime("%Y.%m.%d")
            })
            
    return upcoming


users = [
    {"name": "Анна", "birthday": "1995.02.15"},
    {"name": "Іван", "birthday": "1990.02.16"},
    {"name": "Олег", "birthday": "1988.03.20"},
]

print(get_upcoming_birthdays(users))

