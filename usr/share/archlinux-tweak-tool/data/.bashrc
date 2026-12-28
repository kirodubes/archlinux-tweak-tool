### KIRO-SHELLS
#
# .bashrc — your personal bash configuration
#
# Kiro's default aliases, functions and settings live in:
#
#     /usr/share/kiro/bash/kiro-config.bash
#
# That file is owned by the kiro-bash-config package and is OVERWRITTEN on every
# upgrade — do not edit it. This file loads it, so new Kiro aliases and fixes
# reach you with a normal update.
#
# THIS file (~/.bashrc) is yours and is never touched by upgrades. Put your own
# aliases and settings in ~/.bashrc-personal: it is loaded last, so it overrides
# the Kiro defaults, and kiro-skell does not overwrite it.
#

[[ -f /usr/share/kiro/bash/kiro-config.bash ]] && . /usr/share/kiro/bash/kiro-config.bash

# If not running interactively, don't do anything
[[ $- != *i* ]] && return

#create a file called .bashrc-personal and put all your personal aliases
#in there. They will not be overwritten by kiro-skell.

[[ -f ~/.bashrc-personal ]] && . ~/.bashrc-personal

# reporting tools - leave this in for ATT
