#!/usr/bin/env python3

# Define function ...
def checkAddArgument(
    nodeIn,
    fNameIn,
    /,
):
    """
    Check that all "parser.add_argument()" calls specify the type.
    """

    # Import standard modules ...
    import ast

    # Skip this node if it is not a function call ...
    if not isinstance(nodeIn, ast.Call):
        return

    # Skip this function call if it is not an attribute of a class/module ...
    if not isinstance(nodeIn.func, ast.Attribute):
        return

    # Skip this function call if it is not a "parser.add_argument()" call ...
    if nodeIn.func.attr != "add_argument":
        return
    if nodeIn.func.value.id != "parser":
        return

    # Skip this function call if it is a Boolean flag ...
    skip = False
    for keyword in nodeIn.keywords:
        if keyword.arg == "action":
            if keyword.value.value in (
                "store_false",
                "store_true",
            ):
                skip = True
                break
    if skip:
        return

    # Skip this function call if it sets the argument type ...
    skip = False
    for keyword in nodeIn.keywords:
        if keyword.arg == "type":
            skip = True
            break
    if skip:
        return

    # Print ...
    print(f"\"{fNameIn}\" adds the argument \"{nodeIn.args[0].value}\" without specifying the type.")
