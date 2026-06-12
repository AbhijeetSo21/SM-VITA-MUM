def greet(name):
    """Returns a greeting message."""
    return f"Hello, {name}"

print("__doc__")
print(greet.__doc__)
print("\n\nHelp Function")
help(greet)

help(print)
help(int)
help(object)

print(print.__doc__)
print(int.__doc__)
print(object.__doc__)

