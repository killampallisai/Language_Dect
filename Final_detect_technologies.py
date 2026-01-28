import csv
from pathlib import Path

PROJECT_ROOT = Path.cwd()

# Directories to ignore
IGNORE_DIRS = {
    ".git", "node_modules", "venv", ".venv", "vendor",
    "build", "dist", "target", "out", "__pycache__"
}

def is_ignored(path: Path):
    return any(part in IGNORE_DIRS for part in path.parts)

def find_files(pattern):
    return [
        p for p in PROJECT_ROOT.rglob(pattern)
        if not is_ignored(p)
    ]

def has_manifest(patterns):
    for p in patterns:
        if find_files(p):
            return True
    return False

def node_category():
    if not has_manifest(["package.json"]):
        return None

    src_dirs = ["src", "app"]
    for d in src_dirs:
        for ext in ("*.js", "*.ts", "*.jsx", "*.tsx"):
            if find_files(f"{d}/**/{ext}"):
                return "Primary"

    return "Tooling"

def main():
    report = []

    # -------- Primary Tech Detection --------
    if has_manifest(["pom.xml", "build.gradle"]):
        report.append(["Java", "Primary", "YES"])

    if has_manifest(["composer.json"]):
        report.append(["PHP", "Primary", "YES"])

    if has_manifest(["Gemfile"]):
        report.append(["Ruby", "Primary", "YES"])

    if has_manifest(["requirements.txt", "pyproject.toml"]):
        report.append(["Python", "Primary", "YES"])

    if has_manifest(["Cargo.toml"]):
        report.append(["Rust", "Primary", "YES"])

    if has_manifest(["go.mod"]):
        report.append(["Go", "Primary", "YES"])

    if has_manifest(["*.csproj"]):
        report.append([".NET", "Primary", "YES"])

    # -------- Node.js --------
    node = node_category()
    if node:
        report.append(["Node.js", node, "YES"])

    # -------- Auxiliary --------
    if has_manifest(["Dockerfile"]):
        report.append(["Docker", "Containerization", "YES"])

    if not report:
        report.append(["Unknown", "Unknown", "NO"])

    with open("technology_detection_report.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Technology", "Category", "Detected"])
        writer.writerows(report)

    print("✅ Technology detection completed")
    print("📄 technology_detection_report.csv generated")

if __name__ == "__main__":
    main()
