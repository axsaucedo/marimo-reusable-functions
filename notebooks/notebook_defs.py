import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")

with app.setup:
    # Dependencies used in the reusable functions have to be defined here

    import sys


@app.function
# Functions have to be defined at the very top without any other dependencies
def func_test():
    print("hello from function")
    print(sys.path)


@app.class_definition
# Classes can also be defined, and both can call each other 
#     but cannot depend on other components in the file
class ClassTest:
    def __init__(self):
        func_test()
        print("hello from class")


@app.cell
def _():
    # These functions can be called across other files and projects
    func_test()
    return


@app.cell
def _():
    # And also the classes
    ClassTest()
    return


@app.cell
def _():
    # This script now can be called with both options:
    #     python notebooks/notebook_defs.py
    # and
    #     marimo run notebooks/notebook_defs.py
    return


if __name__ == "__main__":
    app.run()
