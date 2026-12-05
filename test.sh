#!/usr/bin/env bash

# Source run control ...
source "${BASH_ENV}" || exit 1

# Check that non-standard programs are installed. "standard" programs are
# anything that is specified in the POSIX.1-2008 standard (and the IEEE Std
# 1003.1 standard) or that is a BASH builtin command. Therefore, "non-standard"
# programs are anything that does not appear on the following two lists:
#   * https://pubs.opengroup.org/onlinepubs/9699919799/idx/utilities.html
#   * https://www.gnu.org/software/bash/manual/html_node/Bash-Builtins.html
if ! type mktemp &> /dev/null; then
    echo "ERROR: \"mktemp\" is not installed." >&2
    exit 1
fi

# NOTE: Currently, the following PyLint checks are hard-coded to be disabled (so
#       that I can concentrate on fixing all the others first):
#         * C0301 - Line too long
#         * R0801 - Similar lines in %s files

# Define binaries and check that they exist ...
fortitude="${HOME}/Library/Python/3.13/bin/fortitude"
mypy="/opt/local/bin/mypy-3.13"
pylint="/opt/local/bin/pylint-3.13"
python="/opt/local/bin/python3.13"
shellcheck="/opt/local/bin/shellcheck"
if ! type "${fortitude}" &> /dev/null; then
    echo "WARNING: the binary defined in \$fortitude does not exist (FORTRAN checks will be skipped)"
fi
if ! type "${mypy}" &> /dev/null; then
    echo "WARNING: the binary defined in \$mypy does not exist (Python checks will be skipped)"
fi
if ! type "${pylint}" &> /dev/null; then
    echo "WARNING: the binary defined in \$pylint does not exist (Python checks will be skipped)"
fi
if ! type "${python}" &> /dev/null; then
    echo "WARNING: the binary defined in \$python does not exist (Python checks will be skipped)"
fi
if ! type "${shellcheck}" &> /dev/null; then
    echo "WARNING: the binary defined in \$shellcheck does not exist (Shell checks will be skipped)"
fi

# Change directory ...
cd "${HOME}/Repositories" || exit 1

# Loop over Git directories and Git files ...
for g in $(find -X . -name .git 2> /dev/null | sort | cut -c 3-); do
    # Deduce directory ...
    d="$(dirname "${g}")"

    # Skip ones that do not exist ...
    if [[ ! -d "${d}" ]]; then
        continue
    fi

    # Check if the user passed an argument ...
    if [[ -n "${1}" ]]; then
        # Skip this directory if it is not the one the user passed ...
        if [[ "${d}" != "${1}" ]]; then
            continue
        fi
    fi

    # Skip ones that do not have a "git-files.txt" file ...
    if [[ ! -f "${d}/git-files.txt" ]]; then
        echo "WARNING: \"${d}\" is missing a \"git-files.txt\" file."
        continue
    fi

    # Try to find the parent module in the repository and create short-hand ...
    init="$(find "${d}" -type f -name "__init__.py" | sort | head -n 1)"
    prefix="$(dirname "${init}")"

    # **************************************************************************

    # Check that there are FORTRAN files ...
    if grep -E "\.[fF]90\$" "${d}/git-files.txt" &> /dev/null; then
        # Check that Fortitude is installed ...
        if type "${fortitude}" &> /dev/null; then
            # Check that there is a Fortitude configuration file ...
            if [[ -f "${d}/.fortitude.toml" ]]; then
                printf "%-133s : " "Testing \"${d}\" using Fortitude (as a FORTRAN directory)"

                # Run Fortitude on the FORTRAN directory ...
                ${fortitude} check                                              \
                    "${d}" &> "${d}/fortitude.log"

                # Check if it is perfect ...
                if grep -F "All checks passed!" "${d}/fortitude.log" &> /dev/null; then
                    echo "perfect"
                else
                    grep -F "Number of diagnostics:" "${d}/fortitude.log" | cut -d : -f 2
                fi
            else
                # Print warning if there isn't a Fortitude configuration file ...
                echo "WARNING: \"${d}\" is missing a Fortitude configuration file."
            fi
        fi
    fi

    # **************************************************************************

    # Check that there are Python files ...
    if grep -E "\.py\$" "${d}/git-files.txt" &> /dev/null; then
        # Check that Python is installed ...
        if type "${python}" &> /dev/null; then
            # Check that MyPy is installed ...
            if type "${mypy}" &> /dev/null; then
                # Check that there is a MyPy configuration file ...
                if [[ -f "${d}/.mypy.ini" ]]; then
                    # Check if it is a Python module ...
                    if [[ -f "${init}" ]]; then
                        printf "%-133s : " "Testing \"${prefix}\" using MyPy (as a Python module)"

                        # Clean the Python module ...
                        find "${prefix}" -type f -name "*.pyc" -delete
                        find "${prefix}" -type d -name "__pycache__" -delete

                        # Run MyPy on the Python module ...
                        ${mypy}                                                 \
                            "${prefix}" &> "${prefix}/mypy.log"

                        # Check if it is perfect ...
                        if grep -F "Success: no issues found" "${prefix}/mypy.log" &> /dev/null; then
                            echo "perfect"
                        else
                            tail -n 1 "${prefix}/mypy.log"
                        fi
                    fi

                    # Find all of the Python scripts that are not part of Git
                    # submodules or the Python module ...
                    tmp1="$(mktemp)"
                    while IFS= read -r f; do
                        echo "${d}/${f}" >> "${tmp1}"
                    done < <(grep -E "\.py\$" "${d}/git-files.txt" | grep -v -E "^${prefix}/")

                    printf "%-133s : " "Testing \"${d}\" using MyPy (as a Python script directory)"

                    # Run MyPy on the Python script directory ...
                    readarray -t fNames < "${tmp1}"
                    ${mypy}                                                     \
                        "${fNames[@]}" &> "${d}/mypy.log"

                    # Check if it is perfect ...
                    if grep -F "Success: no issues found" "${d}/mypy.log" &> /dev/null; then
                        echo "perfect"
                    else
                        tail -n 1 "${d}/mypy.log"
                    fi

                    # Clean up ...
                    rm "${tmp1}"
                else
                    # Print warning if there isn't a MyPy configuration file ...
                    echo "WARNING: \"${d}\" is missing a MyPy configuration file."
                fi
            fi

            # ******************************************************************

            # Check that PyLint is installed ...
            if type "${pylint}" &> /dev/null; then
                # Check that there is a PyLint configuration file ...
                if [[ -f "${d}/.pylint.ini" ]]; then
                    # Check if it is a Python module ...
                    if [[ -f "${init}" ]]; then
                        printf "%-133s : " "Testing \"${prefix}\" using PyLint (as a Python module)"

                        # Clean the Python module ...
                        find "${prefix}" -type f -name "*.pyc" -delete
                        find "${prefix}" -type d -name "__pycache__" -delete

                        # Run PyLint on the Python module ...
                        ${pylint}                                               \
                            --rcfile="${d}/.pylint.ini"                         \
                            --disable=C0301,R0801                               \
                            "${prefix}" &> "${prefix}/pylint.log"

                        # Check if it is perfect ...
                        if grep -F "Your code has been rated at 10.00/10" "${prefix}/pylint.log" &> /dev/null; then
                            echo "perfect"
                        else
                            grep -F "Your code has been rated at" "${prefix}/pylint.log" | cut -c 29-
                        fi
                    fi

                    # Find all of the Python scripts that are not part of Git
                    # submodules or the Python module ...
                    tmp1="$(mktemp)"
                    while IFS= read -r f; do
                        echo "${d}/${f}" >> "${tmp1}"
                    done < <(grep -E "\.py\$" "${d}/git-files.txt" | grep -v -E "^${prefix}/")

                    printf "%-133s : " "Testing \"${d}\" using PyLint (as a Python script directory)"

                    # Run PyLint on the Python script directory ...
                    readarray -t fNames < "${tmp1}"
                    ${pylint}                                                   \
                        --rcfile="${d}/.pylint.ini"                             \
                        --disable=C0301,R0801                                   \
                        "${fNames[@]}" &> "${d}/pylint.log"

                    # Check if it is perfect ...
                    if grep -F "Your code has been rated at 10.00/10" "${d}/pylint.log" &> /dev/null; then
                        echo "perfect"
                    else
                        grep -F "Your code has been rated at" "${d}/pylint.log" | cut -c 29-
                    fi

                    # Clean up ...
                    rm "${tmp1}"
                else
                    # Print warning if there isn't a PyLint configuration file ...
                    echo "WARNING: \"${d}\" is missing a PyLint configuration file."
                fi
            fi
        fi
    fi

    # **************************************************************************

    # Check that there are BASH files ...
    if grep -E "\.sh\$" "${d}/git-files.txt" &> /dev/null; then
        # Check that ShellCheck is installed ...
        if type "${shellcheck}" &> /dev/null; then
            # Check that there is a ShellCheck configuration file ...
            if [[ -f "${d}/.shellcheckrc" ]]; then
                printf "%-133s : " "Testing \"${d}\" using ShellCheck (as a BASH script directory)"

                # Find all of the BASH scripts that are not part of Git submodules ...
                tmp1="$(mktemp)"
                while IFS= read -r f; do
                    echo "${d}/${f}" >> "${tmp1}"
                done < <(grep -E "\.sh\$" "${d}/git-files.txt")

                # Run ShellCheck on the Shell script directory ...
                ln -sf "${d}/.shellcheckrc" ".shellcheckrc"
                readarray -t fNames < "${tmp1}"
                if ${shellcheck} -x "${fNames[@]}" &> "${d}/shellcheck.log"; then
                    echo "perfect"
                else
                    echo "has issues"
                fi
                rm ".shellcheckrc"

                # Clean up ...
                rm "${tmp1}"
            else
                # Print warning if there isn't a ShellCheck configuration file ...
                echo "WARNING: \"${d}\" is missing a ShellCheck configuration file."
            fi
        fi
    fi
done
