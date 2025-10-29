import os
from os import listdir, getcwd
from os.path import isfile, isdir

# Ask for filepath and change directory to it
os.system('clear')
print("Input filepath or press ENTER to use current working directory")
answer = input()
if answer == "":
    print("DIR: ", getcwd())
    answer = getcwd()
else:
    print("DIR: ", answer)
os.chdir(answer)
print("\nContent found:\n______________________________________________________________")

def nextFolder():
    rootDir = getcwd() # Sets top dir
    funcContents = listdir(rootDir) # Lists contents
    for itemName in funcContents: # For anything top level
        os.chdir(rootDir) # Make sure its still top level
        if isdir(itemName): # If is a directory
            print("Folder   |   "+("   "*(getcwd().count('/')-baseLen))+itemName) # Return dir name
            os.chdir(getcwd()+"/"+itemName) # CD into the folder
            nextFolder() # Repeat 
        elif isfile(itemName):
            print("File     |   "+("   "*(getcwd().count('/')-baseLen))+itemName)
        else:
            print("!BREAK")
            break
        
# Call function
baseLen = getcwd().count('/')
nextFolder()
