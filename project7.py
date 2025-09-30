# from datetime import datetime
# n=datetime.today()
# print(n)


import time
def alarm_clock():
    alarm_time=input("Enter alarm time (HH:MM): ")
    print("Alarm is set:")
    while  True:
        current_time=time.strftime("%H:%M")
        if current_time==alarm_time:
            print("Wake Up Alarm is ringing...")
            break
        time.sleep(30)
alarm_clock()


