import sys
import os


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(1)

    file_name = sys.argv[1]

    if not os.access(file_name, os.R_OK):
        sys.exit(1)

    with open(file_name, "r") as f_in, open("out.txt", "w") as f_out:
        for line in f_in:
            if "pineapple" not in line:
                f_out.write(line)


if __name__ == "__main__":
    main()
