#!/usr/bin/env python3

# Define function ...
def checkCartopy(
    nodeIn,
    fNameIn,
    /,
):
    """
    Check that all "ax*.stock_img()", "ax*.background_img()", "ax*.add_image()",
    "ax*.imshow()" and "ax*.pcolormesh()" calls specify the regrid shape but not
    the interpolation or the resampling.
    """

    # Import standard modules ...
    import ast

    # Skip this node if it is not a function call ...
    if not isinstance(nodeIn, ast.Call):
        return

    # Skip this function call if it is not an attribute of a class/module ...
    if not isinstance(nodeIn.func, ast.Attribute):
        return

    # Skip this function call if it is not a "ax*.add_image()" call or a
    # "ax*.background_img()" call or a "ax*.imshow()" call or a
    # "ax*.pcolormesh()" call or a "ax*.stock_img()" call ...
    if nodeIn.func.attr not in (
        "add_image",
        "background_img",
        "imshow",
        "pcolormesh",
        "stock_img",
    ):
        return
    if not nodeIn.func.value.id.startswith("ax"):
        return

    # Print message if this function call does not set the "regrid_shape"
    # keyword argument ...
    setsKeyword = False
    for keyword in nodeIn.keywords:
        if keyword.arg == "regrid_shape":
            setsKeyword = True
            break
    if not setsKeyword:
        print(f"\"{fNameIn}\" has a \"{nodeIn.func.value.id}.{nodeIn.func.attr}()\" call without specifying \"regrid_shape\".")

    # Print message if this function call sets the "interpolation" keyword
    # argument ...
    setsKeyword = False
    for keyword in nodeIn.keywords:
        if keyword.arg == "interpolation":
            setsKeyword = True
            break
    if setsKeyword:
        print(f"\"{fNameIn}\" has a \"{nodeIn.func.value.id}.{nodeIn.func.attr}()\" call which specifies \"interpolation\".")

    # Print message if this function call sets the "resample" keyword argument ...
    setsKeyword = False
    for keyword in nodeIn.keywords:
        if keyword.arg == "resample":
            setsKeyword = True
            break
    if setsKeyword:
        print(f"\"{fNameIn}\" has a \"{nodeIn.func.value.id}.{nodeIn.func.attr}()\" call which specifies \"resample\".")
