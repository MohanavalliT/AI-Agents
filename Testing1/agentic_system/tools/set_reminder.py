import datetime
import re
import time
import sys

def run(reminder: str, message: str = None) -> str:
    try:
        # Check required packages
        try:
            from dateparser.search import search_dates
        except ImportError:
            return "Missing package: dateparser. Install with 'pip install dateparser'."
        try:
            from win10toast import ToastNotifier
        except ImportError:
            return "Missing package: win10toast. Install with 'pip install win10toast'."

        now = datetime.datetime.now()

        if message is None:
            # Extract time(s) from reminder string
            time_found = search_dates(reminder, settings={'PREFER_DATES_FROM': 'future'})
            if not time_found:
                return "Could not parse reminder time and message."

            # Take the last date found (most specific)
            time_phrase, target_time = time_found[-1]

            # Remove matched time phrase from reminder string
            pattern = re.compile(re.escape(time_phrase), re.IGNORECASE)
            message_candidate = pattern.sub("", reminder, count=1)

            # Clean up message
            message_candidate = re.sub(r"remind me", "", message_candidate, flags=re.IGNORECASE)
            message_candidate = re.sub(r"\bat\b|\bto\b", "", message_candidate, flags=re.IGNORECASE)
            message = message_candidate.strip(" ,:.")

            target = target_time
        else:
            # If message provided separately
            import dateparser
            target = dateparser.parse(reminder, settings={'PREFER_DATES_FROM': 'future'})
            if not target:
                return f"Could not parse reminder time: {reminder}"

        # Adjust time-only reminders to today or tomorrow
        if target.date() == now.date() and target < now:
            target += datetime.timedelta(days=1)

        wait_seconds = (target - now).total_seconds()
        if wait_seconds < 0:
            return f"Reminder time {target.strftime('%Y-%m-%d %H:%M:%S')} is in the past."

        # Show Windows toast notification
        def show_reminder(msg):
            toaster = ToastNotifier()
            toaster.show_toast("Reminder", msg, duration=10)
            print(f"Reminder: {msg}")

        # Wait until the reminder time
        print(f"Reminder scheduled for {target.strftime('%Y-%m-%d %H:%M:%S')} to '{message}'")
        time.sleep(wait_seconds)
        show_reminder(message)

        return f"Reminder triggered for {target.strftime('%Y-%m-%d %H:%M:%S')} to '{message}'"

    except Exception as e:
        return f"Failed to set reminder: {e}"
