#!/usr/bin/env python3

# Define function ...
def checkRun(
    nodeIn,
    fNameIn,
    /,
):
    """
    Check that all "subprocess.run()" calls specify the encoding, the timeout
    and whether to check the result.
    """

    # Import standard modules ...
    import ast

    # Skip this node if it is not a function call ...
    if not isinstance(nodeIn, ast.Call):
        return

    # Skip this function call if it is not an attribute of a class/module ...
    if not isinstance(nodeIn.func, ast.Attribute):
        return

    # Skip this function call if it is not a "subprocess.run()" call ...
    if nodeIn.func.attr != "run":
        return
    if nodeIn.func.value.id != "subprocess":
        return

    # Loop over keyword arguments ...
    for kwArg in (
        "check",
        "encoding",
        "timeout",
    ):
        # Skip this keyword argument if it is set ...
        skip = False
        for keyword in nodeIn.keywords:
            if keyword.arg == kwArg:
                skip = True
                break
        if skip:
            continue

        # Print ...
        print(f"\"{fNameIn}\" uses \"subprocess.run()\" without specifying the \"{kwArg}\" keyword argument.")
