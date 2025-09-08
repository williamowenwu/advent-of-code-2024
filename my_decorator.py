def ask(func):
    def wrapper():
        print("Calling function now")
        func()
        print("Finished")
    return wrapper