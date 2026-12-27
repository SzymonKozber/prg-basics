import random 
class Thermometer:
    def __init__(self):
        self.is_open = False

    def turn_on(self):
        self.is_open = True 

    def turn_off(self):
        self.is_open = False

    def measure(self):
        if self.is_open:
            self.measurement = round(random.uniform(34.0, 42.0), 1)

        
    def state(self):
        if self.is_open:
            if self.measurement >= 37.0 and self.measurement < 41.0:
                print(f'Temperature: {self.measurement}C (fever)')
            if self.measurement < 37.0:
                print(f'Temperature: {self.measurement}C')
            if self.measurement >= 41.0:
                print(f"Temperature: {self.measurement}C (fever) CRITICAL TEMPERATURE")
            
