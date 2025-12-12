def greet_decorators(func):
    def wrapper():
        print("Before function call")
        func()
        print("After function call")
    return wrapper

@greet_decorators
def say_hello():
    print("Hello!")

say_hello()
