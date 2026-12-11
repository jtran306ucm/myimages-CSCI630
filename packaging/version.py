# Other files in packaging get their version from here

import ast
import sys
from pathlib import Path


# Import version from __init__.py
def read_version(project_root: Path) -> str:
    init_file = project_root / "myimages" / "__init__.py"
    source = init_file.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(init_file))

    for node in tree.body:
        if not isinstance(node, ast.Assign):
            continue

        if not any(
            isinstance(target, ast.Name)
            and target.id == "__version__"
            for target in node.targets
        ):
            continue

        try:
            value = ast.literal_eval(node.value)
        except (ValueError, TypeError, SyntaxError):
            break

        if isinstance(value, str) and value.strip():
            return value
        break

    raise ValueError(
        f"Missing or invalid __version__ in {init_file}"
    )


# Verifies version
if __name__ == "__main__":
    try:
        root = Path(__file__).resolve().parent.parent
        print(read_version(root))
    except (OSError, SyntaxError, ValueError) as error:
        print(f"Version error: {error}", file=sys.stderr)
        sys.exit(1)
