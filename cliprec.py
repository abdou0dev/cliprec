import time, os, sys
from pathlib import Path
from datetime import datetime
# Checking if pyperclip is installed.
try:
	import pyperclip
except ModuleNotFoundError:
	print('Please install pyperclip module.\n (sudo apt install python-pyperclip/python3-pyperclip) or (pip install pyperclip)')
	sys.exit()
# Checking if the platform is on wayland environment.
IS_WAYLAND = sys.platform.startswith('linux') and os.environ.get('XDG_SESSION_TYPE') == 'wayland'
# Specifying clipboard entry if IS_WAYLAND.
if IS_WAYLAND:
	pyperclip.set_clipboard('wl-clipboard')
# Clearing terminal
os.system('cls' if os.name == 'nt' else 'clear')
# Fetching current time and date for file naming.
current_time = datetime.now().strftime('%Y-%m-%d_%H-%M')

def save_to_file(content):
	with open(f'clipboard_history/{current_time}.txt', 'w') as f:
		for line in content:
			f.write(line + '\n')
# Checking if clipboard_history directory already exists.
if not (Path.cwd() / 'clipboard_history').exists():
	os.mkdir('clipboard_history')

# A while loop to listen for clipboard entries
content_list = []
previous_content = ''
print('Recording clipboard... press CTRL + C to stop.')
while True:
	try:
		content = pyperclip.paste()
		if content != previous_content:
			content_list.append(content)
			previous_content = content
		# Saving to file on every 5 entries.
		if len(content_list) == 5:
			save_to_file(content_list)
			content_list.clear()
		# checking every 5 seconds. (5 seconds to prevent too much flickering on wayland.)
		time.sleep(5)
	except KeyboardInterrupt:
		save_to_file(content_list)
		print(f'clipboard has been saved to: clipboard_history/{current_time}.txt')
		break
# Printing file content.
print()
with open(f'clipboard_history/{current_time}.txt') as f:
	lines = f.read()
	lines = lines.split('\n')
	for line in lines:
		print(line)