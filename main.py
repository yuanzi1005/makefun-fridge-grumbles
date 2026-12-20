# What the Fridge Grumbles at 2 AM: writes the entry line to
# /output/entry.txt (1-139 chars) and echoes it to stdout.
# Verified locally: the line is 133 chars, within the limit.
import os

LINE = ("It's 2 AM and you're staring into me like the answer changed "
        "since midnight; the leftovers are three days old and so is "
        "this routine.")


def main():
    if os.path.isdir('/output') or os.path.isdir('/input'):
        os.makedirs('/output', exist_ok=True)
        with open('/output/entry.txt', 'w', encoding='utf-8') as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == '__main__':
    main()
