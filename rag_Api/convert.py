import os
import json

def convert_json_folder_to_txt(input_dir="json_data", output_dir="txt_data"):
    os.makedirs(output_dir, exist_ok=True)

    for filename in os.listdir(input_dir):
        if filename.endswith(".json"):
            input_path = os.path.join(input_dir, filename)
            output_path = os.path.join(output_dir, filename.replace(".json", ".txt"))

            with open(input_path, "r", encoding="utf-8") as f:
                try:
                    data = json.load(f)
                except json.JSONDecodeError:
                    print(f"[SKIP] Invalid JSON: {filename}")
                    continue

            all_text = [f"====== {filename} ======\n"]

            # If it's a dict with pages
            if isinstance(data, dict) and "pages" in data:
                for page in data["pages"]:
                    for comp in page.get("components", []):
                        content = comp.get("content", "").strip()
                        if content:
                            all_text.append(content + "\n")
            # If it's a list of dicts
            elif isinstance(data, list):
                for item in data:
                    content = item.get("content", "").strip()
                    if content:
                        all_text.append(content + "\n")
            else:
                print(f"[WARN] Unsupported structure: {filename}")
                continue

            with open(output_path, "w", encoding="utf-8") as f_out:
                f_out.write("\n".join(all_text))

            print(f"[OK] Created: {output_path}")

# Run it
if __name__ == "__main__":
    convert_json_folder_to_txt()
