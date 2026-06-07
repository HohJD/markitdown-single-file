# MarkItDown Single-File Helper

This repository contains a simple Python helper that converts a PDF or other supported file into Markdown using MarkItDown.

## Usage

```sh
python3 markitdown_agent.py "your-file.pdf"
```

This writes the output to `markitdown_output/` inside the project folder by default.

## Requirements

```sh
python3 -m pip install markitdown 'markitdown[pdf]'
```

## Notes

- The script accepts either one file path or a folder path.
- If you pass a folder, every file inside it will be converted.
