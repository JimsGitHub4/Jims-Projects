"""Re-Writing a clock simulator Script Wed. 2025-10-08  10:26
it's now: 13:51 and I just finished a fully functional version.
Of course there is plenty of 'cleaning up' to do yet."""

import time
import winsound
"""The following chimes & strikes dictionaries store the locations in local memory
    of the audio (.wav) files used in this script.  Later these locations could be
    in a repository for more generalized use on other computers."""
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


def play_chime(chime_type):
    winsound.PlaySound(chimes[chime_type], winsound.SND_FILENAME)
    return None


def play_strikes():
    now = time.localtime()  # Current hour for accurate strikes
    hour = now.tm_hour  # Current hour for accurate strikes
    hour_key = str(hour)
    winsound.PlaySound(strikes[hour_key], winsound.SND_FILENAME)
    delay = 60
    time.sleep(delay)
    """Forcing 60 seconds of delay in the 2 commands above,
       prevents double repeating strikes."""
    return None


def pole_time():
    now = time.localtime()
    hour = now.tm_hour
    minutes = now.tm_min
    seconds = now.tm_sec
    print(f"The current local time is:  {hour}:{minutes}:{seconds} in H:M:S format.")

    if minutes == 0 or minutes == 15 or minutes == 30 or minutes == 45:
        print("There is now a 1/4 Hour Event.")
    else:
        print(f"No 1/4 Hour Event, the Minutes are: ", minutes)

    if minutes == 0:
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
        play_chime("three_quarter")

    print("The minutes tests are completed, there are no 'chimes' or 'strikes' required.")
    """The 2 following commands correct to XX:00 - zero minutes for chimes & strikes.
        This will correct within 2 minutes, or poling cycles, of any Quarter Hour event,
        so that chimes & strikes happen in real time within a few seconds of a needed 'event'."""
    delay = float(abs(seconds - 60))
    time.sleep(delay)
    return None

"""The following 'while' loop continuously calls the time poling function.
    Which in turn calls: play_chimes & play_strikes when appropriate."""
while True:
    pole_time()



