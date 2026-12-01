'''
on button press, display the next train for the given stop
'''
import api.get_next_train as get_next_train
from gpiozero import Button
from signal import pause

from utils.stops import get_stop_name

def display_next_train(stop_id):
    stop_name = get_stop_name(stop_id)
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
    # stop_id = input("Enter the stop ID: ")
    stop_id = 'place-unsqu'  # Example stop ID for testing
    display_next_train(stop_id)
    
    button = Button(17)
    button.when_pressed = lambda: display_next_train(stop_id)
    
    print("Press the button to refresh the next train information.")
    pause()

if __name__ == '__main__':
    main()    