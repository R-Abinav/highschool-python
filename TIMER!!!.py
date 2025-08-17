'''import time

def countdown(time_sec):
    while time_sec:
        mins, secs = divmod(time_sec, 60)
        timeformat = '{:02d}:{:02d}'.format(mins, secs)
        print(timeformat, end='\r')
        time.sleep(1)
        time_sec -= 1

    print("stop")

countdown(3600)'''

s="Wikipedia is hosted by the Wikimedia Foundation, a non-profit organization that also hosts a range of other projects."
k=s.split()
print(k)