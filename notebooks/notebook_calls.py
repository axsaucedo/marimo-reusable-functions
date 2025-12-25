import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")

with app.setup:
    # Imports of reusable functions have to be done on relative path
    # i.e. not possible to do from notebooks.test_notebook import ...
    #    even if there is a module defined (i.e. package, __init__.py, etc)

    from notebook_defs import func_test, ClassTest


@app.cell
def _():
    # Similarly new functions can be called out

    func_test()
    return


@app.cell
def _():
    # And similarly these can be called from cells

    ClassTest()
    return


@app.cell
def _():
    # This script now can be called with both options:
    #     python notebooks/notebook_calls.py
    # and
    #     marimo run notebooks/notebook_calls.py
    return


app._unparsable_cell(
    r"""
    !python notebook_calls.py
    """,
    name="_"
)


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
