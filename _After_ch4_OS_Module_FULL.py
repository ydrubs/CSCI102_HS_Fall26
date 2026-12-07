import os

# --- Slide 3
# Get user's home directory (the ~ sets the system path to the home directory)
home = os.path.expanduser("~") # ~ means look for the home directory
print(home)

# # Build Desktop path by combining the home directory with the Desktop directory
desktop_path = os.path.join(home, "Desktop")
print(desktop_path)


# --- slide 4 and 5
##  Create a new directory
folder_name =  "New_Folder" # name of new folder
folder_path = os.path.join(desktop_path, folder_name)
print(folder_path)

# os.mkdir(folder_path) # Only works if the directory does NOT exist, otherwise error if it does


## Avoid errors by checking if the directory already exists
if not os.path.exists(folder_path):
    os.mkdir(folder_path)
else:
    print("Directory already exists")


# --- slide 6
## Create subdirectories from a list
dirs = ['Jan', 'Feb', 'March', 'April']

for d in dirs:
    new_path = os.path.join(folder_path, d)
    print(new_path) # Check the path exists

    if not os.path.exists(new_path):
        os.mkdir(new_path)
    else:
        print("Already Exist")


# --- Slide 7
## Let's create a file in directory we created above

base_path = os.path.join(folder_path) # The directory to the 'MyFolder' path
print(os.listdir(base_path)) # Show all directories inside 'MyFolder'

dir_list = os.listdir(base_path)

## Let's visit every subdirectory in 'MyFolder' and create a text file inside it
for d in dir_list:

    path = os.path.join(base_path, d, 'new_file.txt')

    with open(path, 'w') as f:
        f.write('Hello I am here')


# --- Slide 9 (YOUR TURN)
"""
Given a list: folders = ['payments', 'expenses']

Create a directory called 'payments' and 'expenses' in each directory called Jan, Feb, and March

    For example the Jan directory will contain 'payments' and 'expenses' directories
    
    Hint: Use a loop with listdir like we did above then create a nested loop inside that builds a path to each directory
    
          Include a way to check for directories that already exist in order to avoid errors
"""
folders = ['payments', 'expenses', 'debt', 'vacation']


# 1) Loop through directories inside 'MyFolder'
# 2) Nested loop - loop through the items in the list
# 3) Build a path to each item in the list
# 4) Use a conditional to create a directory ONLY if the directory does NOT exist

# for d in os.listdir(base_path):
#     print(d)
#
#     for folder in folders:
#         path = os.path.join(base_path, d, folder)
#
#         if not os.path.exists(path):
#             os.mkdir(path)
#

## Other interesting thing you can do with the OS module ##

# 1) You can call powershell commands from Python.
#    This one starts a speech engine and converts text to sppech
# text = "How is your day today yoyoyoyoyo"
#
# os.system(
#     'powershell -Command "'
#     'Add-Type -AssemblyName System.Speech; '
#     '$speaker = New-Object System.Speech.Synthesis.SpeechSynthesizer; '
#     f'$speaker.Speak(\'{text}\')'
#     '"'
# )

## 2) This one restarts the computer
##  NOTE!! This will actually restat the computer!
## Make sure to save your work if you want to try

# os.system("shutdown /r /t 10")
# os.system("shutdown /a") # This will cancel the shutdown if executed with the line above