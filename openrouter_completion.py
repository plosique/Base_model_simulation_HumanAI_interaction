import requests
import json
import os
import sys

def get_completion():
    """Get a single completion from the API"""

    prompt = "The following is a conversation between a human and GPT-5"

    response = requests.post(
      url="https://openrouter.ai/api/v1/completions",
      headers={
        "Authorization": f"Bearer {os.getenv('OPENROUTER_API_KEY')}",
        "Content-Type": "application/json"
      },
      data=json.dumps({
        "model": "deepseek/deepseek-v3.1-base",
        "prompt": prompt,
                    

        "max_tokens": 2000,
        "temperature": 1.0
      })

    )
    try:
        result = response.json()
        completion = result['choices'][0]['text']
        return {"prompt": prompt, "completion": completion}
    except Exception as e:
        print(f"Error: {e}")
        print(f"Response text: {response.text}")
        return None


def main():
    if len(sys.argv) != 3:
        print("Usage: python openrouter_completion.py <number_of_runs> <output_file>")
        sys.exit(1)

    try:
        num_runs = int(sys.argv[1])
    except ValueError:
        print("Error: Number of runs must be an integer")
        sys.exit(1)

    output_file = sys.argv[2]
    completions = []

    for i in range(num_runs):
        print(f"Running completion {i+1}/{num_runs}...")
        result = get_completion()
        if result:
            completions.append({
                "run": i+1,
                "prompt": result["prompt"],
                "completion": result["completion"]
            })
        else:
            print(f"Failed to get completion for run {i+1}")

    # Save to JSON file
    with open(output_file, 'w') as f:
        json.dump(completions, f, indent=2)

    print(f"Saved {len(completions)} completions to {output_file}")

if __name__ == "__main__":
    main()
