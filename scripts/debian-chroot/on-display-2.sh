#!/bin/sh
# Launch a command on display :2 
if [ "$#" -eq 0 ]; then
  echo "Usage: on-display-2.sh <command> [args...]" >&2
  exit 1
fi
exec env DISPLAY=:2 "$@"
