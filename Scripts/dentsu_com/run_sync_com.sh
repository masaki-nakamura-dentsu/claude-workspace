#!/bin/bash
export NODE_PATH="$HOME/.local/share/claude-playwright/node_modules"
export PATH="/usr/local/bin:/opt/homebrew/bin:$PATH"
exec node "$(dirname "$0")/sync_outlook_com.js" "$@"
