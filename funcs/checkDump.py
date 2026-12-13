#!/usr/bin/env python3

# Define function ...
def checkDump(
    nodeIn,
    fNameIn,
    /,
):
    """
    Check that all "geojson.dump()" calls, "geojson.dumps()" calls,
    "json.dump()" calls and "json.dumps()" calls specify "allow_nan".
    """

    # Import standard modules ...
    import ast

    # Skip this node if it is not a function call ...
    if not isinstance(nodeIn, ast.Call):
        return

    # Skip this function call if it is not an attribute of a class/module ...
    if not isinstance(nodeIn.func, ast.Attribute):
        return

    # Skip this function call if it is not a "geojson.dump()" call or a
    # "geojson.dumps()" call or a "json.dump()" call or a "json.dumps()" call ...
    if nodeIn.func.attr not in (
        "dump",
        "dumps",
    ):
        return
    if not isinstance(nodeIn.func.value, ast.Name):
        return
    if nodeIn.func.value.id not in (
        "geojson",
        "json",
    ):
        return

    # Skip this function call if it specifies "allow_nan" ...
    skip = False
    for keyword in nodeIn.keywords:
        if keyword.arg == "allow_nan":
            skip = True
            break
    if skip:
        return

    # Print ...
    print(f"\"{fNameIn}\" calls the \"{nodeIn.func.value.id}.{nodeIn.func.attr}()\" without specifying \"allow_nan\".")
