import sys
from insightify.core.orchestrator import run_analysis


def app():
    if len(sys.argv) < 3:
        print("Usage: insightify analyze <file.csv>")
        return

    command = sys.argv[1]
    file_path = sys.argv[2]

    if command == "analyze":
        run_analysis(file_path)
    else:
        print(f"Unknown command: {command}")
