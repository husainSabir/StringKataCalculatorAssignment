import re

def add(numbers: str) -> int:
    # Step 1: empty string
    if numbers == "":
        return 0


    delimiters = [",", "\n"]


    if numbers.startswith("//"):
        header, numbers = numbers.split("\n", 1)

        if header.startswith("//["):
            custom = re.findall(r"\[(.*?)\]", header)
            delimiters.extend(custom)
        else:
            delimiters.append(header[2:])

    # Build regex for splitting
    escaped = [re.escape(d) for d in delimiters]
    pattern = "|".join(escaped)

    parts = re.split(pattern, numbers)

    total = 0
    negatives = []

    for p in parts:
        if p.strip() == "":
            continue

        num = int(p)


        if num < 0:
            negatives.append(num)
            continue

        # Ignore >1000
        if num <= 1000:
            total += num

    if negatives:
        raise ValueError(f"negatives not allowed: {','.join(map(str, negatives))}")

    return total
