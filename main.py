import api.get_next_train as get_next_train
import gpiozero
import time
import utils.stops_led as stops_led

def update_display(stop_id):
    stop_name = stops_led.get_stop_name(stop_id)
    if stop_name:
        print(f"Stop Name: {stop_name}")
    else:
        print("Stop name not found.")
    
    next_train_time = get_next_train.get_next_train(stop_id)
    if next_train_time:
        print(f"The next train departs at: {next_train_time}")
    else:
        print("No upcoming trains found.")

def main():
    stop_id = input("Enter the stop ID: ")
    update_display(stop_id)
    
    button = gpiozero.Button(17)
    button.when_pressed = lambda: update_display(stop_id)
    
    print("Press the button to refresh the next train information.")
    while True:
        time.sleep(1)