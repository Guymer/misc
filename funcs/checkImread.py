#!/usr/bin/env python3

# Define function ...
def checkImread(
    nodeIn,
    fNameIn,
    /,
):
    """
    Warn about "matplotlib.pyplot.imread()" calls.
    """

    # Import standard modules ...
    import ast

    # Skip this node if it is not a function call ...
    if not isinstance(nodeIn, ast.Call):
        return

    # Skip this function call if it is not an attribute of a class/module ...
    if not isinstance(nodeIn.func, ast.Attribute):
        return

    # Skip this function call if it is not a "matplotlib.pyplot.imread()" call ...
    if nodeIn.func.attr != "imread":
        return
    if nodeIn.func.value.attr != "pyplot":
        return
    if nodeIn.func.value.value.id != "matplotlib":
        return

    # Print ...
    print(f"\"{fNameIn}\" calls \"matplotlib.pyplot.imread()\" when it should call \"PIL.Image.open(..., mode = ...)\".")
