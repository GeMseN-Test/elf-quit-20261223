import os

# The Elf Who Quit on Christmas Eve: one resignation note, a single
# line of at most 200 characters, left on Santa's workbench. A calm
# opening, one exact Christmas Eve detail, and a twist in the final
# words whose consequence is still running.
LINE = (
    "Santa, I quit: at 11:52 I held the workshop door for one elf "
    "walking out, and 400 elves later Mrs Claus is putting on "
    "her coat."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
