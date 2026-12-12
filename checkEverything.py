#!/usr/bin/env python3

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

    # Import local modules ...
    import funcs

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
                # TODO: Think about adding `allow_nan = False,` to all
                #       `json.dump()` so that strict JSON is always written.

                # Check everything ...
                funcs.checkAddArgument(node, fName)
                funcs.checkCartopy(node, fName)
                funcs.checkImread(node, fName)
                funcs.checkLegend(node, fName)
                funcs.checkMap(node, fName)
                funcs.checkMode(node, fName)
                funcs.checkOpen(node, fName)
                funcs.checkPost(node, fName)
                funcs.checkRun(node, fName)
                funcs.checkZip(node, fName)
