#!/usr/bin/env python3

# Define function ...
def checkZip(
    nodeIn,
    fNameIn,
    /,
):
    """
    Check that all "zip()" calls specify the strictness.
    """

    # Import standard modules ...
    import ast

    # Skip this node if it is not a function call ...
    if not isinstance(nodeIn, ast.Call):
        return

    # Skip this function call if it is an attribute of a class/module or a
    # subscript ...
    if not isinstance(nodeIn.func, ast.Name):
        return

    # Skip this function call if it is not a "zip()" call ...
    if nodeIn.func.id != "zip":
        return

    # Skip this function call if it sets the "strict" keyword argument ...
    skip = False
    for keyword in nodeIn.keywords:
        if keyword.arg == "strict":
            skip = True
            break
    if skip:
        return

    # Print ...
    print(f"\"{fNameIn}\" uses \"zip()\" without specifying the strictness.")
