import matplotlib.pyplot as plt

LOSS = 0.1      # share of the inside-outside gap lost per hour
HEAT = 1.5      # degrees added per hour when heater is on


def step(temp, outside, heater_on):
    gap = temp - outside
    temp = temp - (gap * LOSS)
    if heater_on:
        temp = temp + HEAT

    return temp


def main():
    temps_off = []
    temps_on = []
    temp_on, temp_off = 20.0, 20.0
    for hour in range(24):
        temp_on = step(temp_on, 10.0, True)
        temps_on.append(temp_on) 
        temp_off = step(temp_off, 10.0, False)
        temps_off.append(temp_off) 

    plt.plot(range(1, 25), temps_off, label="Heater off")
    plt.plot(range(1, 25), temps_on, label="Heater on")
    plt.xlabel("Hour")
    plt.ylabel("Room temperature (°C)")
    plt.legend()
    plt.savefig("day1.png")
    plt.show()

if __name__ == "__main__":
    main()