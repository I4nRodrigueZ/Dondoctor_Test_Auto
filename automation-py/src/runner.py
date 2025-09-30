import sys
from behave.__main__ import main as behave_main
 
def run(tags: str | None = None) -> int:
    args = ["-f", "pretty", "src/features"]
    if tags:
        args.extend(["-t", tags])
    return behave_main(args)
 
if __name__ == "__main__":
    sys.exit(run())