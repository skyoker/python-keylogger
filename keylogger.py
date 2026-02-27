#!/usr/bin/env python3
import os
import sys
import json
import time
import signal
from datetime import datetime
from collections import Counter
from pathlib import Path

try:
    from pynput import keyboard
except ImportError:
    print("pynput not installed. Run: ./setup_venv.sh")
    sys.exit(1)

LOG_FILE = "keystrokes.log"
STATS_FILE = "keystroke_stats.json"
BUFFER_SIZE = 100
PHRASE_MIN_LENGTH = 3
PHRASE_MAX_LENGTH = 10

class Keylogger:
    def __init__(self, log_file=LOG_FILE, stats_file=STATS_FILE):
        self.log_file = Path(log_file)
        self.stats_file = Path(stats_file)
        self.buffer = []
        self.key_counts = Counter()
        self.phrases = Counter()
        self.current_phrase = []
        self.running = True
        self.start_time = datetime.now()

    def on_press(self, key):
        if not self.running:
            return

        try:
            char = key.char
        except AttributeError:
            char = str(key)

        self.key_counts[char] += 1
        self.buffer.append(char)
        self.current_phrase.append(char)

        if len(self.buffer) >= BUFFER_SIZE:
            self.flush_buffer()

        if len(self.current_phrase) >= PHRASE_MIN_LENGTH:
            for length in range(PHRASE_MIN_LENGTH, min(PHRASE_MAX_LENGTH + 1, len(self.current_phrase) + 1)):
                phrase = ''.join(self.current_phrase[-length:])
                if phrase.strip():
                    self.phrases[phrase] += 1

        if char in ['Key.enter', 'Key.space', 'Key.tab']:
            self.current_phrase = []

    def on_release(self, key):
        if key == keyboard.Key.esc:
            self.running = False
            return

    def flush_buffer(self):
        if self.buffer:
            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(''.join(self.buffer))
            self.buffer = []

    def save_stats(self):
        stats = {
            "session_start": self.start_time.isoformat(),
            "session_end": datetime.now().isoformat(),
            "total_keys": sum(self.key_counts.values()),
            "unique_keys": len(self.key_counts),
            "key_frequency": dict(self.key_counts.most_common(100)),
            "top_phrases": dict(self.phrases.most_common(100)),
        }
        with open(self.stats_file, "w", encoding="utf-8") as f:
            json.dump(stats, f, indent=2)

    def signal_handler(self, sig, frame):
        print("\n\nShutting down...")
        self.running = False

    def run(self):
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)

        print(f"Keylogger started. Press ESC to stop.")
        print(f"Logging to: {self.log_file}")
        print(f"Stats file: {self.stats_file}")
        print("Recording keystrokes...")

        with keyboard.Listener(on_press=self.on_press, on_release=self.on_release) as listener:
            listener.join()

        self.flush_buffer()
        self.save_stats()
        print(f"\nSession complete. Stats saved to {self.stats_file}")

if __name__ == "__main__":
    log_file = sys.argv[1] if len(sys.argv) > 1 else LOG_FILE
    stats_file = sys.argv[2] if len(sys.argv) > 2 else STATS_FILE
    
    kl = Keylogger(log_file, stats_file)
    kl.run()
