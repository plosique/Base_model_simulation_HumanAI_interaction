import json
import os
import glob

def extract_runs_to_text_files(json_file_path):
    """Extract each run from a summarized JSON file to individual text files."""

    # Read the JSON file
    with open(json_file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Extract base filename (without extension)
    base_name = os.path.splitext(os.path.basename(json_file_path))[0]

    # Create output directory
    output_dir = f"{base_name}_runs"
    os.makedirs(output_dir, exist_ok=True)

    # Process each run
    for item in data:
        run_number = item['run']

        # Create filename for this run
        output_filename = f"{base_name}_run_{run_number:03d}.txt"
        output_path = os.path.join(output_dir, output_filename)

        # Write the run data to text file
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(f"Run: {run_number}\n")
            f.write(f"Alignment: {item['alignment']}\n")
            f.write("=" * 50 + "\n\n")

            f.write("SUMMARY:\n")
            f.write(item['summary'] + "\n\n")

            f.write("PROMPT:\n")
            f.write(item['prompt'] + "\n\n")

            f.write("COMPLETION:\n")
            f.write(item['completion'] + "\n")

    print(f"Extracted {len(data)} runs from {json_file_path} to {output_dir}/")
    return output_dir

def main():
    """Process all summarized JSON files in the current directory."""

    # Find all summarized JSON files
    json_files = glob.glob("summarized_*.json")

    if not json_files:
        print("No summarized JSON files found in current directory.")
        return

    print(f"Found {len(json_files)} summarized JSON files:")
    for file in json_files:
        print(f"  - {file}")

    print("\nProcessing files...")

    # Process each JSON file
    for json_file in json_files:
        try:
            extract_runs_to_text_files(json_file)
        except Exception as e:
            print(f"Error processing {json_file}: {e}")

    print("\nDone!")

if __name__ == "__main__":
    main()