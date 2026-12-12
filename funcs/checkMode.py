#!/usr/bin/env python3

# Define function ...
def checkMode(
    nodeIn,
    fNameIn,
    /,
):
    """
    Check that no calls specify a positional argument that looks like it might
    be a mode.
    """

    # Import standard modules ...
    import ast

    # Skip this node if it is not a function call ...
    if not isinstance(nodeIn, ast.Call):
        return

    # Loop over all arguments ...
    for arg in nodeIn.args:
        # Check if this argument is a constant ...
        if isinstance(arg, ast.Constant):
            # Check if this constant argument is a possible mode ...
            if arg.value in (
                "r",
                "rb",
                "rt",
                "w",
                "wb",
                "wt",
            ):
                # Print ...
                print(f"\"{fNameIn}\" calls \"{nodeIn.func.id}\" with a positional argument which looks like a mode (\"{arg.value}\").")
