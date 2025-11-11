import json
import os
import sys

# --- Configuration ---
INPUT_JSON_PATH = "summary/tools-summary.json"
OUTPUT_HTML_PATH = "project-reports/project-report.html"
# ---------------------

def generate_html_report():
    if not os.path.exists(INPUT_JSON_PATH):
        print(f"Error: Input file not found at '{INPUT_JSON_PATH}'")
        sys.exit(1)

    output_dir = os.path.dirname(OUTPUT_HTML_PATH)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir, exist_ok=True)
        print(f"Created output directory: '{output_dir}'")

    try:
        with open(INPUT_JSON_PATH, 'r') as f:
            data = json.load(f)

        project_name = data.get('project', 'N/A Project')
        tools_list = data.get('tools', [])

        # --- HTML design with 3D effect and gradient background ---
        html = f"""
        <html>
        <head>
            <meta charset="UTF-8">
            <title>Project Report: {project_name}</title>
            <style>
                body {{
                    font-family: 'Segoe UI', Roboto, Arial, sans-serif;
                    background: linear-gradient(145deg, #0f2027, #203a43, #2c5364);
                    color: #e0e0e0;
                    padding: 40px;
                    text-align: center;
                    box-shadow: inset 0 0 100px rgba(0, 0, 0, 0.6);
                }}
                h1 {{
                    font-size: 36px;
                    color: #4fc3f7;
                    text-shadow: 2px 2px 10px rgba(79,195,247,0.7);
                    margin-bottom: 10px;
                }}
                h2 {{
                    color: #81d4fa;
                    text-shadow: 1px 1px 5px rgba(129,212,250,0.5);
                }}
                .report-box {{
                    background: rgba(255, 255, 255, 0.08);
                    border-radius: 16px;
                    padding: 20px 30px;
                    margin: 20px auto;
                    max-width: 700px;
                    box-shadow: 5px 5px 15px rgba(0,0,0,0.4),
                                -5px -5px 15px rgba(255,255,255,0.05);
                    backdrop-filter: blur(10px);
                    transition: transform 0.3s;
                }}
                .report-box:hover {{
                    transform: scale(1.02);
                }}
                ul {{
                    text-align: left;
                    margin-top: 10px;
                    padding-left: 20px;
                }}
                li {{
                    margin: 10px 0;
                    background: rgba(79,195,247,0.1);
                    padding: 10px;
                    border-radius: 8px;
                    box-shadow: 1px 1px 4px rgba(79,195,247,0.3);
                }}
                footer {{
                    margin-top: 40px;
                    color: #90caf9;
                    font-size: 14px;
                }}
            </style>
        </head>
        <body>
            <h1>Project Report: {project_name}</h1>
            <div class="report-box">
                <h2>Tools Summary</h2>
                <ul>
        """

        for tool in tools_list:
            html += f"<li>{tool}</li>"

        html += """
                </ul>
            </div>
            <footer>
                Generated automatically by GitHub Actions
            </footer>
        </body>
        </html>
        """

        with open(OUTPUT_HTML_PATH, 'w', encoding='utf-8') as html_file:
            html_file.write(html)

        print(f" HTML report generated successfully: '{OUTPUT_HTML_PATH}'")

    except json.JSONDecodeError:
        print(f"Error: Could not decode JSON from '{INPUT_JSON_PATH}'. Check file format.")
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    generate_html_report()
