import calendar
import datetime
import time
import json
import os

FILE = "reminders.json"

# ---------------- JSON Functions ---------------- #
def load_reminders():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return {datetime.datetime.strptime(k, "%Y-%m-%d").date(): v for k, v in json.load(f).items()}
    return {}

def save_reminders(reminders):
    with open(FILE, "w") as f:
        json.dump({str(k): v for k, v in reminders.items()}, f, indent=4)

reminders = load_reminders()

# ---------------- Calendar Functions ---------------- #
def show_month(year, month):
    cal = calendar.TextCalendar(calendar.SUNDAY)
    month_matrix = cal.monthdayscalendar(year, month)

    print(f"\n   {calendar.month_name[month]} {year}")
    print("Su Mo Tu We Th Fr Sa")

    for week in month_matrix:
        row = ""
        for day in week:
            if day == 0:  # empty day
                row += "   "
            else:
                date = datetime.date(year, month, day)
                if date in reminders:  # highlight reminder dates
                    row += f"*{day:2}*"
                else:
                    row += f" {day:2} "
            row += " "
        print(row)

def browse_calendar():
    """Lets user navigate previous and next months infinitely"""
    today = datetime.date.today()
    year, month = today.year, today.month
    
    while True:
        show_month(year, month)
        print("Options: [P]revious month | [N]ext month | [M]ain menu")
        choice = input("Choose: ").lower()
        
        if choice == "p":  # go back one month
            month -= 1
            if month == 0:
                month = 12
                year -= 1
        elif choice == "n":  # go forward one month
            month += 1
            if month == 13:
                month = 1
                year += 1
        elif choice == "m":
            break
        else:
            print("❌ Invalid option!")

# ---------------- Reminder Functions ---------------- #
def add_reminder():
    date_str = input("Enter date (YYYY-MM-DD): ")
    try:
        date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
        text = input("Enter reminder: ")
        reminders.setdefault(date, []).append(text)
        save_reminders(reminders)
        print("✅ Reminder added and saved!")
    except ValueError:
        print("❌ Invalid date format. Use YYYY-MM-DD.")

def view_reminders():
    today = datetime.date.today()
    print("\n📅 Today's Reminders:")
    if today in reminders:
        for r in reminders[today]:
            print(f" - {r}")
    else:
        print("No reminders today.")

def view_all_reminders():
    if not reminders:
        print("\nNo reminders saved.")
        return
    print("\n📖 All Reminders:")
    for date, texts in sorted(reminders.items()):
        print(f"{date}:")
        for r in texts:
            print(f"   - {r}")

def reminder_loop():
    print("⏳ Reminder service started. Press CTRL+C to stop.")
    try:
        while True:
            now = datetime.datetime.now()
            today = now.date()
            if today in reminders:
                for r in reminders[today]:
                    print(f"\n🔔 Reminder: {r} (Today {today})")
            time.sleep(60)  # check every 1 min
    except KeyboardInterrupt:
        print("\n⏹ Reminder service stopped.")

# ---------------- Main Menu ---------------- #
def main():
    while True:
        print("\n=== Calendar & Reminder App ===")
        print("1. Browse calendar (all months)")
        print("2. Add reminder")
        print("3. View today's reminders")
        print("4. View all reminders")
        print("5. Start reminder service")
        print("6. Exit")

        choice = input("Choose option: ")
        
        if choice == "1":
            browse_calendar()
        elif choice == "2":
            add_reminder()
        elif choice == "3":
            view_reminders()
        elif choice == "4":
            view_all_reminders()
        elif choice == "5":
            reminder_loop()
        elif choice == "6":
            print("Goodbye 👋")
            break
        else:
            print("❌ Invalid choice!")

if __name__ == "__main__":
    main()
