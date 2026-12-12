#!/usr/bin/env python3

# Define function ...
def checkPost(
    nodeIn,
    fNameIn,
    /,
):
    """
    Check that all "requests.post()" calls specify the timeout.
    """

    # Import standard modules ...
    import ast

    # Skip this node if it is not a function call ...
    if not isinstance(nodeIn, ast.Call):
        return

    # Skip this function call if it is not an attribute of a class/module ...
    if not isinstance(nodeIn.func, ast.Attribute):
        return

    # Skip this function call if it is not a "requests.post()" call ...
    if nodeIn.func.attr != "post":
        return
    if nodeIn.func.value.id != "requests":
        return

    # Skip this function call if it sets the "timeout" keyword argument ...
    skip = False
    for keyword in nodeIn.keywords:
        if keyword.arg == "timeout":
            skip = True
            break
    if skip:
        return

    # Print ...
    print(f"\"{fNameIn}\" uses \"requests.post()\" without specifying the timeout.")
