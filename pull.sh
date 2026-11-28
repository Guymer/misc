#!/usr/bin/env bash

# Source run control ...
source "${BASH_ENV}" || exit 1

# Check that non-standard programs are installed. "standard" programs are
# anything that is specified in the POSIX.1-2008 standard (and the IEEE Std
# 1003.1 standard) or that is a BASH builtin command. Therefore, "non-standard"
# programs are anything that does not appear on the following two lists:
#   * https://pubs.opengroup.org/onlinepubs/9699919799/idx/utilities.html
#   * https://www.gnu.org/software/bash/manual/html_node/Bash-Builtins.html
if ! type git &> /dev/null; then
    echo "ERROR: \"git\" is not installed." >&2
    exit 1
fi

# Change directory ...
cd "${HOME}/Repositories" || exit 1

# Loop over repositories ...
for d in */.git; do
    echo "Checking \"$(dirname "${d}")\" ..."

    # Change directory ...
    cd "$(dirname "${d}")" || exit 1

    # Pull everything ...
    git pull --ff-only --recurse-submodules=yes
    git submodule init
    git remote prune origin
    git gc --auto

    # Change directory ...
    cd "${HOME}/Repositories" || exit 1
done
