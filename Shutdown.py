#generate a program to define the shutdown function
def shutdown():
    print("Shutting down the system...")
    # Here you can add code to perform any necessary cleanup before shutting down
    # For example, you might want to save any unsaved work or close open files
    # Finally, you can call the system shutdown command
    import os
    os.system("shutdown /s /t 1")  # This command will shut down the system immediately
# Call the shutdown function to execute the shutdown process
shutdown()