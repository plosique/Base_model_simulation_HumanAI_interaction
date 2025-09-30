import json
import sys
import os

def convert_json_to_text(json_file):
    """Convert JSON completions file to readable text format"""

    try:
        with open(json_file, 'r') as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"Error: File {json_file} not found")
        return
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in {json_file}")
        return

    # Create output filename
    base_name = os.path.splitext(json_file)[0]
    output_file = f"{base_name}.txt"

    with open(output_file, 'w') as f:
        f.write("JSON DATA REPORT\n")
        f.write("=" * 50 + "\n\n")

        for i, item in enumerate(data, 1):
            f.write(f"ITEM {i}\n")
            f.write("-" * 20 + "\n")

            for key, value in item.items():
                f.write(f"{key.upper()}:\n{value}\n\n")

            f.write("=" * 50 + "\n\n")

    print(f"Converted {json_file} to {output_file}")

def main():
    if len(sys.argv) != 2:
        print("Usage: python json_to_text.py <json_file>")
        sys.exit(1)

    json_file = sys.argv[1]
    convert_json_to_text(json_file)

if __name__ == "__main__":
    main()