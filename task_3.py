# task_3


import sys


def parse_log_line(line):
    # YYYY-MM-DD HH:MM:SS LEVEL Message...
    parts = line.strip().split(" ", 3)
    if len(parts) < 4:
        raise ValueError(f"Bad log line format: {line!r}")
    date, time_, level, message = parts
    return {"date": date, "time": time_, "level": level.upper(), "message": message}


def load_logs(file_path):
    logs = []
    with open(file_path, "r", encoding="utf-8") as f:
        for raw_line in f:
            if not raw_line.strip():
                continue
            logs.append(parse_log_line(raw_line))
    return logs


def filter_logs_by_level(logs, level):
    lvl = level.upper()
    return list(filter(lambda log: log.get("level") == lvl, logs))


def count_logs_by_level(logs):
    counts = {}
    for log in logs:
        lvl = log.get("level", "UNKNOWN")
        counts[lvl] = counts.get(lvl, 0) + 1
    return counts


def display_log_counts(counts):
    order = ["INFO", "DEBUG", "ERROR", "WARNING"]
    all_levels = order + sorted([k for k in counts.keys() if k not in order])

    header_left = "Рівень логування"
    header_right = "Кількість"
    print(f"{header_left} | {header_right}")
    print(f"{'-' * len(header_left)}-|{'-' * (len(header_right) + 1)}")

    for lvl in all_levels:
        if lvl in counts:
            print(f"{lvl:<14} | {counts[lvl]}")


def display_log_details(logs, level):
    lvl = level.upper()
    print(f"\nДеталі логів для рівня '{lvl}':")
    for log in logs:
        print(f"{log['date']} {log['time']} - {log['message']}")


def main(argv):
    if len(argv) < 2:
        print("Usage: python task_3.py /path/to/logfile.log [level]")
        return 1

    file_path = argv[1]
    level = argv[2] if len(argv) >= 3 else None

    try:
        logs = load_logs(file_path)
    except FileNotFoundError:
        print(f"Error: file not found: {file_path}")
        return 1
    except PermissionError:
        print(f"Error: no permission to read file: {file_path}")
        return 1
    except UnicodeDecodeError:
        print("Error: cannot read file (encoding problem). Try saving it as UTF-8.")
        return 1
    except ValueError as e:
        print(f"Error: {e}")
        return 1
    except OSError as e:
        print(f"Error: cannot read file: {e}")
        return 1

    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if level:
        filtered = filter_logs_by_level(logs, level)
        display_log_details(filtered, level)

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))


