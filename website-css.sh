#!/bin/bash
set -euo pipefail
#####################################################################
# Author    : Erik Dubois
# Website   : https://kiroproject.be
#####################################################################
#
#   DO NOT JUST RUN THIS. EXAMINE AND JUDGE. RUN AT YOUR OWN RISK.
#
#   Purpose:
#   - Builds docs/dist/tailwind.css for the ATT website from
#     website-css/. Run it after a change of classes in docs/index.html
#     or in the language menu of website-i18n.py.
#
#   Why: GitHub Pages serves docs/ as it is, without a build step, so
#   the finished stylesheet is committed.
#
#####################################################################

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"

#####################################################################
# Colors
#####################################################################
if command -v tput >/dev/null 2>&1 && [[ -t 1 ]]; then
    RED="$(tput setaf 1)"
    GREEN="$(tput setaf 2)"
    YELLOW="$(tput setaf 3)"
    BLUE="$(tput setaf 4)"
    CYAN="$(tput setaf 6)"
    RESET="$(tput sgr0)"
else
    RED="" GREEN="" YELLOW="" BLUE="" CYAN="" RESET=""
fi

#####################################################################
# Logging
#####################################################################
log_section() {
    echo
    echo "${GREEN}############################################################################${RESET}"
    echo "$1"
    echo "${GREEN}############################################################################${RESET}"
    echo
}

log_info() {
    echo
    echo "${BLUE}############################################################################${RESET}"
    echo "$1"
    echo "${BLUE}############################################################################${RESET}"
    echo
}

log_warn() {
    echo
    echo "${YELLOW}############################################################################${RESET}"
    echo "$1"
    echo "${YELLOW}############################################################################${RESET}"
    echo
}

log_error() {
    echo
    echo "${RED}############################################################################${RESET}"
    echo "$1"
    echo "${RED}############################################################################${RESET}"
    echo
}

log_success() {
    echo
    echo "${GREEN}############################################################################${RESET}"
    echo "$1"
    echo "${GREEN}############################################################################${RESET}"
    echo
}

#####################################################################
# Error handling
#####################################################################
on_error() {
    local lineno="$1"
    local cmd="$2"
    echo
    echo "${RED}ERROR on line ${lineno}: ${cmd}${RESET}"
    echo
    sleep 10
}

trap 'on_error "$LINENO" "$BASH_COMMAND"' ERR

#####################################################################
# Functions
#####################################################################
find_tailwind() {
    # TAILWIND wins; else the one of the Kiro website, which has the same look.
    TAILWIND="${TAILWIND:-${HOME}/KIRO-SPECIAL/kiro-website/node_modules/.bin/tailwindcss}"
    if [[ ! -x "${TAILWIND}" ]]; then
        log_error "tailwindcss 3 not found. Install it (npm install tailwindcss@3) and set TAILWIND to its path"
        exit 1
    fi
}

build_css() {
    local output="${SCRIPT_DIR}/docs/dist/tailwind.css"

    log_section "Building the stylesheet of the ATT website"
    mkdir -p "$(dirname "${output}")"
    "${TAILWIND}" \
        -c "${SCRIPT_DIR}/website-css/tailwind.config.js" \
        -i "${SCRIPT_DIR}/website-css/tailwind.input.css" \
        -o "${output}" \
        --minify
    log_info "Built docs/dist/tailwind.css: $(numfmt --to=iec "$(stat -c%s "${output}")")"
}

#####################################################################
# Main
#####################################################################
main() {
    find_tailwind
    build_css
    log_success "$(basename "$0") done"
}

main "$@"
