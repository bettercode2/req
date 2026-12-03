from pathlib import Path
import re

CORS_BLOCK = """<?php
header("Access-Control-Allow-Origin: *");
header("Access-Control-Allow-Methods: GET, POST, PUT, PATCH, DELETE, OPTIONS");
header("Access-Control-Allow-Headers: Content-Type, Authorization, X-Requested-With");
if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(204);
    exit;
}
?>
"""


def add_cors_to_php(file_path: Path) -> str:
    content = file_path.read_text(encoding="utf-8")

    # Skip if Access-Control-Allow-Origin is already present
    if re.search(r"Access-Control-Allow-Origin", content, flags=re.IGNORECASE):
        return "skipped (already has CORS header)"

    # If the file starts with <?php, insert right after the opening tag
    match = re.match(r"^(\s*<\?php(?:\s+[^\r\n]*)?\r?\n?)", content, flags=re.IGNORECASE)
    if match:
        opening_tag = match.group(1)
        rest = content[len(opening_tag):]
        headers_only = (
            'header("Access-Control-Allow-Origin: *");\n'
            'header("Access-Control-Allow-Methods: GET, POST, PUT, PATCH, DELETE, OPTIONS");\n'
            'header("Access-Control-Allow-Headers: Content-Type, Authorization, X-Requested-With");\n'
            "if (($_SERVER['REQUEST_METHOD'] ?? '') === 'OPTIONS') {\n"
            "    http_response_code(204);\n"
            "    exit;\n"
            "}\n"
        )
        updated = opening_tag + headers_only + rest
    else:
        # Pure HTML/template file or file without <?php at the top
        updated = CORS_BLOCK + content

    file_path.write_text(updated, encoding="utf-8")
    return "updated"


def main() -> None:
    current_dir = Path(".")
    # Use rglob("*.php") instead of glob("*.php") if you want subdirectories too
    php_files = sorted(current_dir.glob("*.php"))

    if not php_files:
        print("No .php files found in the current directory.")
        return

    for php_file in php_files:
        status = add_cors_to_php(php_file)
        print(f"{php_file.name}: {status}")


if __name__ == "__main__":
    main()