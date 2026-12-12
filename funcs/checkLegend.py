#!/usr/bin/env python3

# Define function ...
def checkLegend(
    nodeIn,
    fNameIn,
    /,
):
    """
    Check that all "ax*.legend()" calls specify the location.
    """

    # Import standard modules ...
    import ast

    # Skip this node if it is not a function call ...
    if not isinstance(nodeIn, ast.Call):
        return

    # Skip this function call if it is not an attribute of a class/module ...
    if not isinstance(nodeIn.func, ast.Attribute):
        return

    # Skip this function call if it is not a "ax*.legend()" call ...
    if nodeIn.func.attr != "legend":
        return
    if not nodeIn.func.value.id.startswith("ax"):
        return

    # Skip this function call if it sets the "loc" keyword argument ...
    skip = False
    for keyword in nodeIn.keywords:
        if keyword.arg == "loc":
            skip = True
            break
    if skip:
        return

    # Print ...
    print(f"\"{fNameIn}\" adds a legend to \"{nodeIn.func.value.id}\" without specifying the location.")
