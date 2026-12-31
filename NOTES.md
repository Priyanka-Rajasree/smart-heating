# Research log

## Dec 30: baseline rules
Setup: outside 5°C, room starts at 18°C, comfort 19°C,
people home before 8 and from 18.
heater adds 1.5°C every hour. 
runday is called n different situations like keep heater always on or off. runday represent each hour of a day.

| Rule        | Cold hours | Heater hours |
|-------------|-----------:|-------------:|
| Always off  | 14         | 0            |
| Always on   | 6          | 24           |
| Thermostat  | 13         | 13           |

Finding: 
-> when heater was always off, no heated hours and out of 24, 14 were cold means temp below 19
-> when heater was always on, 24 heated hours ( heater on all 24 hours) and out of 24, 6 were cold because temperature started from 18 and it took 6 hours to reach 19, the comfortable temperature.
-> Next is the thermostat - returns the cold scenario. means if people are home and temp below comfort, then it is true. IT returns true means turn on heater. Then temperature goes up, only then. It saves energy but is cold most evenings. because even if cold, it only starts heating after 18, if temp is low.
The room drops to about 9°C while people are out, and heating cannot reach 19°C before midnight.

Idea to test next: what simple change to the rule would fix the evening?
-> make the room reach a comfortable temperature before some one reach home, but not  too early. like after 5pm
This is the preheat.
if temperature is below comfort and someone home or hours below pre heat hour. Check whther people is home for the mornings.
is_home(hour): midnight to 8 AM, and 6 PM to midnight.
hour >= PREHEAT_HOUR: the extra hours before they arrive, like 5 PM.
Tried to start preheating at 17,15,12 and 10

## Dec 30: pre-heating (HEAT = 1.5)
Heater also allowed from PREHEAT_HOUR if below 19°C.
My guess: starting 3 hours early (hour 15) would fix the evening.

| Pre-heat from | Cold hours | Heater hours |
|---------------|-----------:|-------------:|
| None (thermostat) | 13     | 13           |
| 17            | 13         | 14           |
| 15            | 13         | 16           |
| 12            | 13         | 19           |
| 10            | 13         | 21           |

Finding: pre-heating used more energy but did not reduce cold hours at all. Even starting at 10 AM, the room never reached 19°C
by midnight. Near 19°C the heater gains only about 0.1°C per hour, because heat loss almost cancels the 1.5°C it adds.
Conclusion: the heater is too weak for 5°C outside. Timing can't fix it.

At 10°C outside, pre-heating from 12 to 15 warms the room by 6 PM. So the best start time depends on outside temperature.

Next test: a stronger heater (HEAT = 3.0).
A bigger heater uses more power every hour it's on, so Measure energy as heater hours × HEAT.
