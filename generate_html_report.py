import json
import os
import sys

# --- Configuration ---
INPUT_JSON_PATH = "summary/tools-summary.json"
OUTPUT_HTML_PATH = "project-reports/project-report.html"
# ---------------------

def generate_html_report():
    # Ensure input file exists
    if not os.path.exists(INPUT_JSON_PATH):
        print(f"Error: Input file not found at '{INPUT_JSON_PATH}'")
        sys.exit(1)

    # Ensure output directory exists
    output_dir = os.path.dirname(OUTPUT_HTML_PATH)
    if output_dir and not os.path.exists(output_dir):
        # os.makedirs creates parent directories if they don't exist
        os.makedirs(output_dir, exist_ok=True)
        print(f"Created output directory: '{output_dir}'")

    try:
        # Read the JSON data
        with open(INPUT_JSON_PATH, 'r') as f:
            data = json.load(f)

        # Generate the HTML content
        project_name = data.get('project', 'N/A Project')
        tools_list = data.get('tools', [])

        html = f"<html><body><h1>Project Report: {project_name}</h1><ul>"
        for tool in tools_list:
            html += f"<li>{tool}</li>"
        html += "</ul></body></html>"

        # Write the HTML file
        with open(OUTPUT_HTML_PATH, 'w') as html_file:
            html_file.write(html)

        print(f"Successfully generated HTML report: '{OUTPUT_HTML_PATH}'")

    except json.JSONDecodeError:
        print(f"Error: Could not decode JSON from '{INPUT_JSON_PATH}'. Check file format.")
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    generate_html_report()
