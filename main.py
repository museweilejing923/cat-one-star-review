"""Cat one-star review: a chair for his back, a keyboard for her butt."""
import os, sys
ENTRY = "One star. He bought a chair for his back and a keyboard for my butt. I am the meeting now."
MAX_LEN = 130
MAX_WORDS = 22
REQUIRED_PARTS = ("One star", "keyboard for my butt", "I am the meeting now")
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def word_count(line):
    """Count the review's words the way the word limit does."""
    return len(line.split())
def validate_shape(line):
    """Check the review fits the gate shape."""
    if line.strip() == "": reject("review is blank")
    if line != line.strip(): reject("review carries edge whitespace")
    if "  " in line: reject("review carries a double space")
    if len(line) > MAX_LEN: reject(f"review runs past {MAX_LEN} characters")
    if word_count(line) > MAX_WORDS: reject(f"review runs past {MAX_WORDS} words")
    if any(ord(ch) < 32 for ch in line): reject("review carries a control character")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        reject("review is not encodable as UTF-8")
def validate_voice(line):
    """Check the cat keeps its grievance and punchline."""
    for part in REQUIRED_PARTS:
        if part not in line: reject(f"review must keep {part}")
    if not line.endswith("."): reject("review must close with a period")
def check_entry(line):
    """Run every review check in order."""
    validate_shape(line)
    validate_voice(line)
def emit(path):
    with open(path, "wb") as fh:
        fh.write(EXPECTED)
def confirm(path):
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED: reject("written bytes differ from entry")
def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emit(path); confirm(path)
if __name__ == "__main__":
    main()
