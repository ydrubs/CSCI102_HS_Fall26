import os

# --- Slide 3
# Get user's home directory (the ~ sets the system path to the home directory)
pass



# # Build Desktop path by combining the home directory with the Desktop directory
pass


# --- slide 4 and 5
##  Create a new directory
pass # name of new folder
# Only works if the directory does NOT exist, otherwise error if it does



## Avoid errors by checking if the directory already exists
pass




# --- slide 6
## Create subdirectories from a list

dirs = ['Jan', 'Feb', 'March']

pass


# --- Slide 7
## Let's create a file in directory we created above

pass # The directory to the 'MyFolder' path
pass # Show all directories inside 'MyFolder'

## Let's visit every subdirectory in 'MyFolder' and create a text file inside it
pass



# --- Slide 9 (YOUR TURN)
"""
Given a list: folders = ['payments', 'expenses']

Create a directory called 'payments' and 'expenses' in each directory called Jan, Feb, and March

    For example the Jan directory will contain 'payments' and 'expenses' directories
    
    Hint: Use a loop with listdir like we did above then create a nested loop inside that builds a path to each directory
    
          Include a way to check for directories that already exist in order to avoid errors
"""
folders = ['payments', 'expenses']

# 1) Loop through directories inside 'MyFolder'
# 2) Nested loop - loop through the items in the list
# 3) Build a path to each item in the lsit
# 4) Use a conditional to create a directory ONLY if the directory does NOT exist

pass





## Other interesting thing you can do with the OS module ##

# 1) You can call powershell commands from Python.
#    This one starts a speech engine and converts text to sppech
text = "Python can ask Windows to speak this text out loud."

os.system(
    'powershell -Command "'
    'Add-Type -AssemblyName System.Speech; '
    '$speaker = New-Object System.Speech.Synthesis.SpeechSynthesizer; '
    f'$speaker.Speak(\'{text}\')'
    '"'
)

## 2) This one restarts the computer
##  NOTE!! This will actually restat the computer!
## Make sure to save your work if you want to try

# os.system("shutdown /r /t 10")
# os.system("shutdown /a") # This will cancel the shutdown if executed with the line above