#!/usr/bin/env python3

# Define function ...
def checkAddArgument(nodeIn, fNameIn, /):
    """
    Check that all "parser.add_argument()" calls specify the type.
    """

    # Skip this node if it is not a function call (or if it is not an attribute
    # call) ...
    if not isinstance(nodeIn, ast.Call):                                        # pylint: disable=E0606
        return
    if not isinstance(nodeIn.func, ast.Attribute):                              # pylint: disable=E0606
        return

    # Skip this node if it is not a "parser.add_argument()" call ...
    if nodeIn.func.attr != "add_argument":
        return
    if nodeIn.func.value.id != "parser":
        return

    # Skip this node if it is a Boolean flag ...
    skip = False
    for keyword in nodeIn.keywords:
        if keyword.arg == "action":
            if keyword.value.value in ["store_false", "store_true",]:
                skip = True
                break
    if skip:
        return

    # Skip this node if it sets the argument type ...
    skip = False
    for keyword in nodeIn.keywords:
        if keyword.arg == "type":
            skip = True
            break
    if skip:
        return

    # Print ...
    print(f"\"{fNameIn}\" adds the argument \"{nodeIn.args[0].value}\" without specifying the type.")

# Define function ...
def checkCartopy(nodeIn, fNameIn, /):
    """
    Check that all "ax*.stock_img()", "ax*.background_img()", "ax*.add_image()",
    "ax*.imshow()" and "ax*.pcolormesh()" calls specify the regrid shape but not
    the interpolation or the resampling.
    """

    # Skip this node if it is not a function call (or if it is not an attribute
    # call) ...
    if not isinstance(nodeIn, ast.Call):                                        # pylint: disable=E0606
        return
    if not isinstance(nodeIn.func, ast.Attribute):                              # pylint: disable=E0606
        return

    # Skip this node if it is not a "ax*.stock_img()" call or a
    # "ax*.background_img()" call or a "ax*.add_image()" call or a
    # "ax*.imshow()" call or a "ax*.pcolormesh()" call ...
    if nodeIn.func.attr not in [
        "stock_img",
        "background_img",
        "add_image",
        "imshow",
        "pcolormesh",
    ]:
        return
    if not nodeIn.func.value.id.startswith("ax"):
        return

    # Print message if this node does not set the "regrid_shape" keyword
    # argument ...
    setsKeyword = False
    for keyword in nodeIn.keywords:
        if keyword.arg == "regrid_shape":
            setsKeyword = True
            break
    if not setsKeyword:
        print(f"\"{fNameIn}\" has a \"{nodeIn.func.value.id}.{nodeIn.func.attr}()\" call without specifying \"regrid_shape\".")

    # Print message if this node sets the "interpolation" keyword argument ...
    setsKeyword = False
    for keyword in nodeIn.keywords:
        if keyword.arg == "interpolation":
            setsKeyword = True
            break
    if setsKeyword:
        print(f"\"{fNameIn}\" has a \"{nodeIn.func.value.id}.{nodeIn.func.attr}()\" call which specifies \"interpolation\".")

    # Print message if this node sets the "resample" keyword argument ...
    setsKeyword = False
    for keyword in nodeIn.keywords:
        if keyword.arg == "resample":
            setsKeyword = True
            break
    if setsKeyword:
        print(f"\"{fNameIn}\" has a \"{nodeIn.func.value.id}.{nodeIn.func.attr}()\" call which specifies \"resample\".")

# Define function ...
def checkImread(nodeIn, fNameIn, /):
    """
    Warn about "matplotlib.pyplot.imread()" calls.
    """

    # Skip this node if it is not a function call (or if it is not an attribute
    # call) ...
    if not isinstance(nodeIn, ast.Call):                                        # pylint: disable=E0606
        return
    if not isinstance(nodeIn.func, ast.Attribute):                              # pylint: disable=E0606
        return

    # Skip this node if it is not a "matplotlib.pyplot.imread()" call ...
    if nodeIn.func.attr != "imread":
        return
    if nodeIn.func.value.attr != "pyplot":
        return
    if nodeIn.func.value.value.id != "matplotlib":
        return

    # Print ...
    print(f"\"{fNameIn}\" calls \"matplotlib.pyplot.imread()\" when it should call \"PIL.Image.open(..., mode = ...)\".")

# Define function ...
def checkLegend(nodeIn, fNameIn, /):
    """
    Check that all "ax*.legend()" calls specify the location.
    """

    # Skip this node if it is not a function call (or if it is not an attribute
    # call) ...
    if not isinstance(nodeIn, ast.Call):                                        # pylint: disable=E0606
        return
    if not isinstance(nodeIn.func, ast.Attribute):                              # pylint: disable=E0606
        return

    # Skip this node if it is not a "ax*.legend()" call ...
    if nodeIn.func.attr != "legend":
        return
    if not nodeIn.func.value.id.startswith("ax"):
        return

    # Skip this node if it sets the "loc" keyword argument ...
    skip = False
    for keyword in nodeIn.keywords:
        if keyword.arg == "loc":
            skip = True
            break
    if skip:
        return

    # Print ...
    print(f"\"{fNameIn}\" adds a legend to \"{nodeIn.func.value.id}\" without specifying the location.")

# Define function ...
def checkMap(nodeIn, fNameIn, /):
    """
    Check that all "map()" calls specify the strictness.
    """

    # Skip this node if it is not a function call (or if it is not an attribute
    # call) ...
    if not isinstance(nodeIn, ast.Call):                                        # pylint: disable=E0606
        return
    if not isinstance(nodeIn.func, ast.Name):                                   # pylint: disable=E0606
        return

    # Skip this node if it is not a "map()" call ...
    if nodeIn.func.id != "map":
        return

    # Skip this node if it sets the "strict" keyword argument ...
    skip = False
    for keyword in nodeIn.keywords:
        if keyword.arg == "strict":
            skip = True
            break
    if skip:
        return

    # Print ...
    print(f"\"{fNameIn}\" uses \"map()\" without specifying the strictness.")

# Define function ...
def checkMode(nodeIn, fNameIn, /):
    """
    Check that no calls specify a positional argument that looks like it might
    be a mode.
    """

    # Skip this node if it is not a function call (or if it is not an attribute
    # call) ...
    if not isinstance(nodeIn, ast.Call):                                        # pylint: disable=E0606
        return
    if not isinstance(nodeIn.func, ast.Name):                                   # pylint: disable=E0606
        return

    # Loop over all arguments ...
    for arg in nodeIn.args:
        # Check if this argument is a constant ...
        if isinstance(arg, ast.Constant):
            # Check if this constant argument is a possible mode ...
            if arg.value in frozenset(
                [
                    "r",
                    "rb",
                    "rt",
                    "w",
                    "wb",
                    "wt",
                ]
            ):
                # Print ...
                print(f"\"{fNameIn}\" calls \"{nodeIn.func.id}\" with a positional argument which looks like a mode (\"{arg.value}\").")

# Define function ...
def checkOpen(nodeIn, fNameIn, /):
    """
    Check that all "open()" calls specify the mode.
    """

    # Skip this node if it is not a function call (or if it is not an attribute
    # call) ...
    if not isinstance(nodeIn, ast.Call):                                        # pylint: disable=E0606
        return
    if not isinstance(nodeIn.func, ast.Name):                                   # pylint: disable=E0606
        return

    # Skip this node if it is not a "open()" call ...
    if nodeIn.func.id != "open":
        return

    # Skip this node if it sets the "mode" keyword argument ...
    skip = False
    for keyword in nodeIn.keywords:
        if keyword.arg == "mode":
            skip = True
            break
    if skip:
        return

    # Print ...
    print(f"\"{fNameIn}\" uses \"open()\" without specifying the mode.")

# Define function ...
def checkPost(nodeIn, fNameIn, /):
    """
    Check that all "requests.post()" calls specify the timeout.
    """

    # Skip this node if it is not a function call (or if it is not an attribute
    # call) ...
    if not isinstance(nodeIn, ast.Call):                                        # pylint: disable=E0606
        return
    if not isinstance(nodeIn.func, ast.Attribute):                              # pylint: disable=E0606
        return

    # Skip this node if it is not a "requests.post()" call ...
    if nodeIn.func.attr != "post":
        return
    if nodeIn.func.value.id != "requests":
        return

    # Skip this node if it sets the "timeout" keyword argument ...
    skip = False
    for keyword in nodeIn.keywords:
        if keyword.arg == "timeout":
            skip = True
            break
    if skip:
        return

    # Print ...
    print(f"\"{fNameIn}\" uses \"requests.post()\" without specifying the timeout.")

# Define function ...
def checkRun(nodeIn, fNameIn, /):
    """
    Check that all "subprocess.run()" calls specify the encoding, the timeout
    and whether to check the result.
    """

    # Skip this node if it is not a function call (or if it is not an attribute
    # call) ...
    if not isinstance(nodeIn, ast.Call):                                        # pylint: disable=E0606
        return
    if not isinstance(nodeIn.func, ast.Attribute):                              # pylint: disable=E0606
        return

    # Skip this node if it is not a "subprocess.run()" call ...
    if nodeIn.func.attr != "run":
        return
    if nodeIn.func.value.id != "subprocess":
        return

    # Loop over keyword arguments ...
    for kwArg in ["check", "encoding", "timeout",]:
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

# Define function ...
def checkZip(nodeIn, fNameIn, /):
    """
    Check that all "zip()" calls specify the strictness.
    """

    # Skip this node if it is not a function call (or if it is not an attribute
    # call) ...
    if not isinstance(nodeIn, ast.Call):                                        # pylint: disable=E0606
        return
    if not isinstance(nodeIn.func, ast.Name):                                   # pylint: disable=E0606
        return

    # Skip this node if it is not a "zip()" call ...
    if nodeIn.func.id != "zip":
        return

    # Skip this node if it sets the "strict" keyword argument ...
    skip = False
    for keyword in nodeIn.keywords:
        if keyword.arg == "strict":
            skip = True
            break
    if skip:
        return

    # Print ...
    print(f"\"{fNameIn}\" uses \"zip()\" without specifying the strictness.")

# Use the proper idiom in the main module ...
# NOTE: See https://docs.python.org/3.13/library/multiprocessing.html#the-spawn-and-forkserver-start-methods
if __name__ == "__main__":
    # Import standard modules ...
    import argparse
    import ast

    # Import my modules ...
    try:
        import pyguymer3
    except:
        raise Exception("\"pyguymer3\" is not installed; run \"pip install --user PyGuymer3\"") from None

    # **************************************************************************

    # Create argument parser and parse the arguments ...
    parser = argparse.ArgumentParser(
           allow_abbrev = False,
            description = "Check Python scripts.",
        formatter_class = argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "dName",
        help = "the folder to check",
        type = str,
    )
    parser.add_argument(
        "--debug",
        action = "store_true",
          help = "print debug messages",
    )
    args = parser.parse_args()

    # **************************************************************************

    # TODO: Check that "mode" is present for all "open()" calls, e.g.,
    #       "PIL.Image.open()" too.

    # Loop over files in folder ...
    for fName in pyguymer3.return_file_list(
        args.dName,
            allowHidden = True,
                  debug = args.debug,
        follow_symlinks = False,
        return_symlinks = False,
    ):
        # Skip files which are not Python scripts ...
        if not fName.endswith(".py"):
            continue

        # Skip Python scripts which are known Git submodules ...
        if "/openflights/" in fName:
            continue
        if "/ourairports-data/" in fName:
            continue
        if "/stations/" in fName:
            continue
        if "/validator/" in fName:
            continue

        # Load the Python script ...
        with open(
            fName,
            encoding = "utf-8",
                mode = "rt",
        ) as fObj:
            src = fObj.read()

        # Parse the Python script ...
        tree = ast.parse(src)

        # Loop over bodies ...
        for body in tree.body:
            # Loop over nodes in the body ...
            for node in ast.walk(body):
                # Check everything ...
                checkAddArgument(node, fName)
                checkCartopy(node, fName)
                checkImread(node, fName)
                checkLegend(node, fName)
                checkMap(node, fName)
                checkMode(node, fName)
                checkOpen(node, fName)
                checkPost(node, fName)
                checkRun(node, fName)
                checkZip(node, fName)
