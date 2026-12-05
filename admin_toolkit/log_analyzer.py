from collections import Counter
from pathlib import Path

KEYWORDS = {
    "ERROR": ("error", "failed", "failure", "critical", "fatal"),
    "WARNING": ("warning", "warn"),
    "INFO": ("info", "started", "completed", "success"),
}

def analyze_log(log_file):
    path = Path(log_file).expanduser()
    if not path.is_file():
        raise ValueError(f"Log file does not exist: {path}")
    counts = Counter()
    examples = {level: [] for level in KEYWORDS}
    total_lines = 0
    with path.open("r", encoding="utf-8", errors="replace") as file:
        for line_number, line in enumerate(file, start=1):
            total_lines += 1
            lowered = line.lower()
            for level, words in KEYWORDS.items():
                if any(word in lowered for word in words):
                    counts[level] += 1
                    if len(examples[level]) < 5:
                        examples[level].append((line_number, line.rstrip()))
    return {"total_lines": total_lines, "counts": counts, "examples": examples}

def display(log_file):
    result = analyze_log(log_file)
    print(f"\n--- LOG ANALYSIS: {log_file} ---")
    print(f"Total lines: {result['total_lines']}")
    for level in KEYWORDS:
        print(f"{level}: {result['counts'][level]}")
        for number, line in result["examples"][level]:
            print(f"  Line {number}: {line}")
