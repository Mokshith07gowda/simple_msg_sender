import pywhatkit as pwk
import pyautogui
import time

phone_number = "+917975948386" 
message = "Hello! IRFAN, this is a test message from Python script."

pwk.sendwhatmsg_instantly(phone_number, message, wait_time=10, tab_close=False)

time.sleep(12)  

pyautogui.press("enter")
