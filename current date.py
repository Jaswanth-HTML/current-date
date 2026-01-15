from datetime import date, time, datetime

# Calling the today
# Function of date class
today = date.today()
now = datetime.now()
print(f"""Today's date is {today}
Current time and date is {now}""")

# Printing date's components
print("\nToday's components", today.year, today.month, today.day)