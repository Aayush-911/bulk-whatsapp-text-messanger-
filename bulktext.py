import pywhatkit as kit
import time

# List of phone numbers with country code eg -india +91
numbers = [
   "+91**********",
   "+91**********",
   "+91**********",
   "+91**********",
   "+91**********",
   "+91**********",
   "+91**********"
]

# message to be sent 
message = "Greetings! My name is *************. I’m currently developing an automation system using Python, and this message is being delivered through my test prototype. " 
"My goal is to understand how automated communication tools function and to experiment with message delivery workflows. " 
"This message is only for testing purposes and does not require any action from your side. Thank you for helping me test the system."

       # Time when sending starts
start_hour = 12      #time in 24 hrs format
start_minute = 00

for num in numbers:
    print(f"Sending to {num}...")
    try:
        kit.sendwhatmsg(num, message, start_hour, start_minute)
        print("Sent!")
    except Exception as e:
        print(f"Failed to send to {num}: {e}")
    

    start_minute += 1  
    time.sleep(2)

