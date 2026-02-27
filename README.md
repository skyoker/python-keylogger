# PyKeylog - Portable Keylogger for AI Training Data

## Quick Start

```bash
./setup_venv.sh   # Create virtual environment
./run.sh           # Start keylogging (press ESC to stop)
```

## Output Files

- `keystrokes.log` - Raw keystroke log
- `keystroke_stats.json` - Key frequency + top phrases

## System Requirements

### Linux (X11) - Recommended
```bash
sudo usermod -aG input $USER
# Log out and back in
```

### Linux (Wayland)
```bash
sudo pacman -S ydotool
# ydotool requires no additional permissions
```

### macOS
System Settings → Privacy & Security → Accessibility → Add Python

### Windows
Works out of the box (run as Administrator for best results)

## Portability

To use on another machine:
1. Copy this folder
2. Run `./setup_venv.sh` 
3. Run `./run.sh`

The venv is not portable across OSes - rebuild on each target system.
