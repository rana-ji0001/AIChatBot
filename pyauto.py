import pyautogui
import time
import pyperclip

# Give yourself 3 seconds to open the correct window
time.sleep(3)

# Step 1: Click at (1192, 1168)
pyautogui.click(1192, 1168)

time.sleep(1)  # small pause

# Step 2: Drag from (538, 170) to (1840, 1018)
pyautogui.moveTo(555, 267)
pyautogui.dragTo(1840, 1018, duration=1, button='left')

# Step 3: Copy (Ctrl+C)
pyautogui.hotkey("ctrl", "c")
time.sleep(0.5)

# Step 4: Store copied text in a variable
copied_text = pyperclip.paste()

# Print or use the variable
print("Copied Text:\n", copied_text)

