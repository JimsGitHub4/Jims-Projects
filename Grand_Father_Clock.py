import sys
import time
import winsound
# from datetime import datetime
# import pygame

now = time.localtime()
hour = now.tm_hour
minutes = now.tm_min
time_of_day = hour

"""Note: Modify the Python Script
to change the Python module search path
(sys.path) programmatically: per suggestion by
Grok AI"""

"""Note: I'm revisiting this code on
Thr. 4/16/25 at 19:04 shrinking my focus down
to only the time functions. The goal is to get
a working Grandfather Clock simulation."""

"""Note: I'm revisiting this code on
Wed. 6/11/25 at 04:48 adding the logic.
at 05:15 I achieved the first rudimentary
logic prove out for local time of hours and
Quarter Hour! At 05:30 Proved Out Half Past
the Hour. At 05:45 Proved Out Three Quarters
Past the Hour. Finally, at 06:00 Proved Out
Top of the Hour."""


sys.path.insert(0, 'C:/Users/Jim/Anaconda3/lib/site-packages/pygame')
# import pygame
# print(pygame.__file__)

# Begin following Groks suggested code...
# Sound file paths - replace with your .wav files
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



"""Fri. 8/15/25 at 19:42 Following Groks suggestions
to fix play_strikes Note: the section below always
executes regardless of the time (in minutes) ignoring
the 'Top of the Hour' criteria. I'm going to comment
it out to test my 00 minutes or Top of the Hour
testing logic."""


def play_strikes():
    hour_key = str(hour)

    if hour_key in strikes:
        try:
            winsound.PlaySound(strikes[hour_key], winsound.SND_FILENAME)
        except RuntimeError as e:
            print(f"Error playing sound for hour {hour_key}:")
    else:
        print(f"No sound file found for hour {hour_key}")

if __name__ == "__main__":
    print("A Place Holder for play_strikes")
    # play_strikes() # Uncomment this line to make active.
# And the hour strikes will play no matter what the time.

"""Fri. 8/15/25 at 19:56
Note: the above code from Grok2 works! It plays the full hour
including chimes and strikes and matches the correct
hour of the Day.  Now I just need to copy this code into
the 'Top of the Hour' section of my code and all should
be well... I hope."""



# now = time.localtime()
# hour = now.tm_hour
# minutes = now.tm_min


"""Fri. 2025-08-15 at 08:15 the next 2 lines are functional,
they're just commented out while the code is under
development."""
# print(f"The Local Time in Hours is now:", hour)
# print(f"The Local Time in Minutes is now:", minutes)


"""Note: I'm commenting this section out..."""
# if hour == 8:
#     pygame.mixer.init()
#     chime = pygame.mixer.Sound("Full_Hour_8.wav")
#     chime.play()
#
# else:
#     print("End of Process.")

# pygame.mixer.init()
# chime = pygame.mixer.Sound("Full_Hour_4")
# chime.play()

# pygame.mixer.init()
# chime = pygame.mixer.Sound("Full_Hour_4")
# chime.play()

formatted_time = time.strftime("%I:%M %p")
print(formatted_time)


# My third attempt a more generalized minutes test... Thr 8/14/25 at 21:43 - 22:00
"""Note: Now all of the quarter hour values have been tested to accept
when the quarter hours conditions are true, i.e., the time is: Top of The Hour,
One Quarter Past the Hour, Half Past the Hour, or Three Quarters past the Hour.
And Reject when None of the Quarter Hour conditions are True (not play the
quarter hour files).
The next step is to re-write this to determine which of the Quarter Hours is
True and then play the correct audio file."""

"""Fri. 15 Aug. 2025 at 17:04
Note: the four lines of code
below were the first time the program 
played the chimes and strikes together correctly.
Remember the strike files include the 'Top of
the Hour' chimes in the .wav files for every
possible Hour of the day."""


if minutes == 00:
    print("Top of The Hour is True")
    print(f"The Hour of Day is now =", time_of_day)
    print(f"The Minutes are now = :", minutes)
    print("Calling Up play_strikes")
    play_strikes()  # This is the only correct place to
    # Call play_strikes - At Top of Hour...


elif minutes == 15:
    print("Quarter Past the Hour is True")
    play_chime("quarter")
    print(f"End of the Quarter Hour Minutes Process!")


elif minutes == 30:
    print("Half Past the Hour is True")
    play_chime("half")
    # print("This is just a Test...")
    # play_strikes()
    # The 2 lines directly above passed and prove out
    # That calling play_strikes will work from any
    # Quarter Hour test section of code
    print(f"End of the Quarter Hour Minutes Process!")


elif minutes == 45:
    print("Three Quarters Past the Hour is True")
    play_chime("three_quarter")
    print(f"End of the Quarter Hour Minutes Process!")


else:
    print("None of the Quarter Hours are True")
    print(f"And the minutes are currently ", minutes)
    print(f"End of the Quarter Hour Minutes Process!")


"""Fri. 15 Aug. 2025 at 17:08
Now that I have the above (approx. 20 lines of code)
working well enough.  The next step is to assign the
current hour of the day to the strike_type=_____ variable
name. That should complete a working prototype!!!

20:50 I had to get Grok to help with the variable mentioned
above."""

"""Fri. 15 Aug. 25 at 22:02
Sweet Success... The Base Version or 'Prototype'
of my GrandFather Clock Python Program is now
completed.  It works now by manually executing the
code. My next steps include:
1) Making it execute automatically every
1,200 milliseconds or so.
2) Make it more Pythonic.
3) Later on - Write it in Rust so it can be
executed from any computer hitting the server
where the code resides.
I'm Thrilled with this success!"""

