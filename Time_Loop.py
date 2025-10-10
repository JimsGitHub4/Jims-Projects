"""This is my first attempt to write a
script to pole the time for use with
the Grand Father Clock emulator code."""

"""Fri. 2025-09-12 at 11:21 The First Successful
working (admittedly rudimentary) code for polling
the time and playing correct chimes & strikes."""

"""Note: This code never worked properly - while
debugging I abandoned it and wrote: Time_Check.py
that script works & is fully functional.
Thr. 2025-10-09."""

# import sys
import time
from datetime import datetime
import winsound

delay = 0
introduce_delay = 0
now = time.localtime()
hour = now.tm_hour
minutes = now.tm_min
seconds = now.tm_sec
time_of_day = hour

chimes = {
    "quarter": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Quarter_Hour.wav",
    "half": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Half_Hour.wav",
    "three_quarter": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/3Quarter_Hour.wav",

}

strikes = {
    "0": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_12.wav",
    "1": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_1.wav",
    "2": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_2.wav",
    "3": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_3.wav",
    "4": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_4.wav",
    "5": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_5.wav",
    "6": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_6.wav",
    "7": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_7.wav",
    "8": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_8.wav",
    "9": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_9.wav",
    "10": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_10.wav",
    "11": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_11.wav",
    "12": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_12.wav",
    "13": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_1.wav",
    "14": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_2.wav",
    "15": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_3.wav",
    "16": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_4.wav",
    "17": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_5.wav",
    "18": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_6.wav",
    "19": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_7.wav",
    "20": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_8.wav",
    "21": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_9.wav",
    "22": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_10.wav",
    "23": "D:Grok2/Screen Shots Search History/Coding/GrandFather Chimes/Audio Files/Full_Hour_11.wav",
}
"""Adding in a section to isolate Minutes."""
"""Note: Fri. 8/29/25 08:10 The logic just below
correctly captured the 'Top of the Hour' for the
first time. But there are still some errors...
printing Minutes tests completed. No Chimes or
Strikes Required at this time - that's wrong at
the Top of the Hour..."""


def play_chime(chime_type):
    winsound.PlaySound(chimes[chime_type], winsound.SND_FILENAME)


def play_strikes():
    now = time.localtime()  # Corrected hour for accurate strikes
    hour = now.tm_hour  # Corrected hour for accurate strikes
    hour_key = str(hour)
    print(f"From inside play_strikes, the hour is = ", hour)  # This line is for Troubleshooting only.
    winsound.PlaySound(strikes[hour_key], winsound.SND_FILENAME)
    if hour_key in strikes:
        try:
            winsound.PlaySound(strikes[hour_key], winsound.SND_FILENAME)
        except RuntimeError as e:
            print(f"Error playing sound for hour {hour_key}:")
    else:
        print(f"No sound file found for hour {hour_key}")




# start_timer(interval_seconds=20)


#        print("\nTimer Stopped by User.")



def pole_for_time():
    now = time.localtime()
    hour = now.tm_hour
    minutes = now.tm_min
    seconds = now.tm_sec
#    print("Polling Now")
    print("Minutes are now: ", minutes)  # Confirming Minutes are correct
    print(f"Polling Time:{datetime.now().strftime('%H:%M:%S:.%f')}")
#    print(f"Polling Time - Shorthand Output:{datetime.now().strftime('%H:%M')}")

    if minutes == 0 or minutes == 15 or minutes == 30 or minutes == 45:
        print("There is now a 1/4 Hour Event.")
    else:
        print(f"No 1/4 Hour Event, the Minutes are: ", minutes)

    if minutes == 0:
        now = time.localtime()
        hour = now.tm_hour
        print("Top of the Hour")
        print(f"The hour is now: ", hour)
        print("Both Chimes & Strikes are Required...")
        play_strikes()

    elif minutes == 15:
        print("1/4 Past the Hour")
        play_chime("quarter")

    elif minutes == 30:
        print("1/2 Past the Hour")
        play_chime("half")

    elif minutes == 45:
        print("3/4 Past the Hour")
        print("Three Quarters Past the Hour is True")
        play_chime("three_quarter")
#    time.sleep(45)
    print(f"End of the Quarter Hour Minutes Process!")

    print("Minutes tests completed. No Chimes or Strikes Required at this time.")
#    return minutes

# pole_for_time()
"""Sets up a Polling Timer that runs independently.
To Stop, you must manually terminate the script."""


# def start_timer(interval_seconds=35, true=None):  # PyCharm made me add in true=None.
# def start_timer(interval_seconds, true=None):  # PyCharm made me add in true=None.
def start_timer():
    print("Starting Timer...")
    # if minutes == 0 or minutes == 15 or minutes == 30 or minutes == 45 or seconds >= 0:
    #     print(f"The seconds at the start-up were = ", seconds)
    #     time.sleep(12)
    #     pole_for_time()

    delay = float(abs(now.tm_sec - 60))
    delay_duration = delay
#    introduce_delay=(delay_duration)
    print(f"The calculated delay is = {delay_duration}")
#    return delay_duration


    # else:
    #     print(f"Test for events not met, pole again later", seconds)
    #     time.sleep(12)
    #     pole_for_time()




    while True:
        if minutes == 0 or minutes == 15 or minutes == 30 or minutes == 45 or seconds >= 0:
#            print(f"The seconds at the start-up were = ", seconds)
#           delay = float(abs(now.tm_sec - 60))
#            delay_duration = delay
            delay_duration = 60.5
            time.sleep(delay_duration)
            pole_for_time()
        else:
            print(f"Test for events not met, pole again later", seconds)
            time.sleep(delay_duration)
            pole_for_time()
#        pole_for_time()
#        time.sleep(50)
#        print("From Inside the Timer Minutes are now: ", minutes)

#pole_for_time()
start_timer()
#pole_for_time()

# start_timer(interval_seconds=20)


#        print("\nTimer Stopped by User.")

"""Note: This basic Polling Script runs and
Polls accurately the time_of_day.  Now I need
to add in some logic and interface it to the
GrandFather Clock script. Mon. 2025-08-25 at
21:12"""
