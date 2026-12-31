from room import step, HEAT
from occupants import too_cold, is_home, COMFORT
OUTSIDE = 5.0
PREHEAT_HOUR = 15

def setback(temp, hour):
    if is_home(hour) and temp < COMFORT:
        return True
    if not is_home(hour) and temp < 16:
        return True
    return False

def preheat(temp, hour):
    if temp < COMFORT:
        if is_home(hour) or hour >= PREHEAT_HOUR:
            return True
    return False
       # your code: heat if (someone is home OR hour >= PREHEAT_HOUR)
          # AND temp is below COMFORT
            
            
def thermostat(temp, hour):
    return too_cold(temp, hour)


#run one day, hour by hour, and score it with two numbers
def run_day(heater_rule):
    temp = 18.0
    cold_hours = 0 #hours where someone was home and the room was below 19°C(bad for people).
    heater_hours = 0 # hours the heater was on (bad for energy).
    heater_flipped = 0
    previous_status = False
    for hour in range(24):
        heater_on = heater_rule(temp, hour)
        if heater_on is not previous_status:
            previous_status = heater_on
            heater_flipped = heater_flipped + 1
        temp = step(temp, OUTSIDE, heater_on)
        if heater_on:heater_hours = heater_hours+1
        if too_cold(temp, hour): cold_hours = cold_hours +1
        print(f"At {hour} o'clock, temperature is {round(temp,1)} and heater is {heater_on} ")

    return cold_hours, heater_hours * HEAT, heater_flipped

def always_off(temp, hour):
    return False

def always_on(temp,hour):
    return True

if __name__ == "__main__":
    #print("Always off : ", run_day(always_off))
    #print("Always on : ", run_day(always_on))
    #print("Thermostat:", run_day(thermostat))
    #print("Preheat:", run_day(preheat))
    print("Set back:", run_day(setback))


"""
Later the thermostat and 
the AI agent will just be smarter rules, plugged into the same run_day.

Your part: the three missing lines inside the loop:
Update temp with step(temp, OUTSIDE, heater_on).
If heater_on, add 1 to heater_hours.
If too_cold(temp, hour), add 1 to cold_hours.
Then run sim.py and you'll see two pairs of numbers, (cold_hours, heater_hours), 
one for each rule."""

