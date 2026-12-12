#!/usr/bin/env python3

# Define function ...
def checkOpen(
    nodeIn,
    fNameIn,
    /,
):
    """
    Check that all "open()", "XXX.open()", "XXX.YYY.open()" and
    "XXX.YYY.ZZZ.open()" calls specify the mode.
    """

    # Import standard modules ...
    import ast

    # Skip this node if it is not a function call ...
    if not isinstance(nodeIn, ast.Call):
        return

    # Skip this function call if it is a subscript ...
    if isinstance(nodeIn.func, ast.Subscript):
        return

    # Check if this function call is not an attribute of a class/module ...
    if isinstance(nodeIn.func, ast.Name):
        # Skip this function call if it is not an "open()" call ...
        if nodeIn.func.id != "open":
            return

        # Skip this function call if it sets the "mode" keyword argument ...
        skip = False
        for keyword in nodeIn.keywords:
            if keyword.arg == "mode":
                skip = True
                break
        if skip:
            return

        # Print ...
        print(f"\"{fNameIn}\" uses \"open()\" without specifying the mode.")
        return

    # Check if this function call is an attribute of a class/module ...
    if isinstance(nodeIn.func, ast.Attribute):
        # Skip this function call if it is not an "open()" call ...
        if nodeIn.func.attr != "open":
            return

        # Skip this function call if it sets the "mode" keyword argument ...
        skip = False
        for keyword in nodeIn.keywords:
            if keyword.arg == "mode":
                skip = True
                break
        if skip:
            return

        # Check if this function call's parent is not also an attribute of a
        # class/module ...
        if isinstance(nodeIn.func.value, ast.Name):
            # Print ...
            print(f"\"{fNameIn}\" uses \"{nodeIn.func.value.id}.open()\" without specifying the mode.")
            return

        # Check if this function call's parent is also an attribute of a
        # class/module ...
        if isinstance(nodeIn.func.value, ast.Attribute):
            # Check if this function call's grand-parent is not also an
            # attribute of a class/module ...
            if isinstance(nodeIn.func.value.value, ast.Name):
                # Print ...
                print(f"\"{fNameIn}\" uses \"{nodeIn.func.value.value.id}.{nodeIn.func.value.attr}.open()\" without specifying the mode.")
                return

            # Check if this function call's grand-parent is also an attribute of
            # a class/module ...
            if isinstance(nodeIn.func.value.value, ast.Attribute):
                # Check if this function call's great-grand-parent is not also
                # an attribute of a class/module ...
                if isinstance(nodeIn.func.value.value.value, ast.Name):
                    # Print ...
                    print(f"\"{fNameIn}\" uses \"{nodeIn.func.value.value.value.id}.{nodeIn.func.value.value.attr}.{nodeIn.func.value.attr}.open()\" without specifying the mode.")
                    return

        # Cry ...
        raise Exception(f"how deep is {ast.dump(nodeIn)}?") from None

    # Cry ...
    raise Exception("this should never happen") from None
