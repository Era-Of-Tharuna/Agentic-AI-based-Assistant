import datetime
import os

def open_calculator():
    os.system("calc")

def get_time():
    now = datetime.datetime.now().strftime("%I:%M %p")
    return f"The current time is {now}"

def exit_assistant():
    return "EXIT"
