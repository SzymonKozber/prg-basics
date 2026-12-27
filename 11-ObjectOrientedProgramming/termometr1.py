from termometr import Thermometer
def main():
    thermometer = Thermometer()
    thermometer.turn_on()
    thermometer.measure()
    thermometer.state()
    thermometer.turn_off()

if __name__ == "__main__":
    main()