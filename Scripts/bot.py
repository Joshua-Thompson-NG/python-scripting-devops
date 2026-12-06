"""
Simple Auto Clicker Script for Idle Games
"""
import pyautogui as pag

pag.PAUSE = 0.5  # Sets a pause of 0.5 seconds after every action.

# Get current mouse position
# x,y =  pag.position()
# print(f"Current mouse position: x={x}, y={y}")

x = 204
y = 515

def start_auto_clicker(x, y):
    while True:
        pag.click(x, y, button='left')
        if pag.position() != (x, y):
            print("Mouse moved from the target position. Stopping auto clicker.")
            break
        if keyboard.is_pressed('q'):  # Press 'q' to stop the auto clicker
            print("Stopping auto clicker.")
            break
if pag.position() == (x, y):
    print("Mouse is at the correct position. Starting auto clicker...")
    start_auto_clicker(x, y)
else:
    pag.moveTo(x, y, duration=1)  
    print(f"Mouse moved to the target position: x={x}, y={y}. Starting auto clicker...")
    start_auto_clicker(x, y)

