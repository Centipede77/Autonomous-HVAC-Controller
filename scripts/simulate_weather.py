import random
import time

while True:
    temperature = round(random.uniform(5, 30), 1)
    humidity = round(random.uniform(35, 80), 1)
    print(f"Simulated weather -> temp: {temperature} C, humidity: {humidity}%")
    time.sleep(5)