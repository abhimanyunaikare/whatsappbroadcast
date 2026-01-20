import pywhatkit as kit
import pandas as pd
import time
import pyautogui

# Load your Excel data
data = pd.read_excel("contacts.xlsx")

# Path to your image (Ensure it is in the same folder)
image_path = "banner.png" 

print("Starting in 10 seconds... Open Brave and stay on WhatsApp Web.")
time.sleep(10)

for index, row in data.iterrows():
    phone_no = "+" + str(row['Number']).strip()
    print(f"Sending to: {phone_no}")
    
    # 1. Open chat and 'Copy' the image to clipboard
    # wait_time=25 gives Brave enough time to load the chat
    kit.sendwhats_image(phone_no, image_path, "नक्की भेटूयात या गुरूवारी सायं ७ वा मयूर कॉलोनीत", wait_time=25)
    
    # 2. Wait for image to 'paste' and hit ENTER
    time.sleep(3)
    pyautogui.press('enter') 
    
    # 3. Wait before next message to avoid WhatsApp ban
    print("Waiting for next...")
    time.sleep(15)

print("Process Complete! All 40 brochures sent.")