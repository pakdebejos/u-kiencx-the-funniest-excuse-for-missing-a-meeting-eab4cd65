"""Three Alarms, All Snoozing: one-line entry for make.fun.

The program writes exactly one line - the funniest excuse an employee could actually say to their boss after forgetting an important meeting, one English sentence of at most 20 words - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 85 UTF-8 characters, inside the 1-150 gate.
"""
import os

LINE = 'Sorry, I set three alarms for the meeting, and all three politely snoozed each other.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
