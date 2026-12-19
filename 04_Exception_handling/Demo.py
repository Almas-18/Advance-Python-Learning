# KeyboardInterrupt
try:
    while True:
        num = input('Enter or ctrl+c to stop')

except KeyboardInterrupt:
    print('program terminated by user!!!')

# KeyboardInterrupt occurs when the user manually
# stops program execution by pressing Ctrl + C.