import os


SUBJECT = "urgent"
BODY = "no rush"


def build_line():
    return (
        "Boss, your 2am email, "
        + SUBJECT
        + " in the subject and "
        + BODY
        + " in the body, has me awake drafting a reply that is urgent and slow."
    )


def write_entry(path, line):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, mode=0o755)
        os.chmod(out_dir, 0o755)
    out_path = os.path.join(out_dir, "entry.txt")
    write_entry(out_path, build_line())
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()