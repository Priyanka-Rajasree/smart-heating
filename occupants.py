COMFORT = 19.0

def is_home(hour):
    #True when someone is home
    if hour in range(8,18):
        return False
    return True

def too_cold(temp, hour):
    #True only if someone is home AND temp is below COMFORT
    if is_home(hour):
        if temp < COMFORT:
            return True
    return False

#bug
""" if is_home and (temp < COMFORT):
        return True
    return False"""

def main():
    if too_cold(18, 23):
        print("Cold")
    else:
        print("is home and temp 18, how is that not cold")
    #below_comfort = 25
    """for hour in range(24):
        if too_cold(below_comfort,hour):
            print(f"It is too cold at {hour} when temperature is {below_comfort}")
        else:
            print(f"It is okay at {hour} when temperature is {below_comfort}")"""
   
        
"""        if is_home(hour):
            print(f"Not so cold at {hour}")
        else:
            print(f"we are not home at {hour}")"""


if __name__ == "__main__":
    main()