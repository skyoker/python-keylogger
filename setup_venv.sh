#!/bin/bash
set -e

# Check if running Wayland or X11
if [ "$XDG_SESSION_TYPE" = "wayland" ]; then
    echo "Wayland detected. For keylogging on Wayland, you need:"
    echo "  1. Install ydotool: sudo pacman -S ydotool"
    echo "  2. Or switch to X11 session"
    echo ""
    echo "Installing python-evdev for X11 support..."
fi

# Check for evdev
if ! python3 -c "import evdev" 2>/dev/null; then
    echo "Note: python-evdev not found system-wide."
    echo "On Arch Linux, you may need: sudo pacman -S python-evdev"
    echo "Or add your user to 'input' group: sudo usermod -aG input \$USER"
    echo "Then log out and back in."
fi

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
