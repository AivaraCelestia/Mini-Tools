# Mini Tools

Three lightweight, zero-dependency utilities built with Python and single-file HTML for everyday file organization, focus tracking, and CSV cleanup.

## Tools

- **`temizle.py`** — Groups files in a target directory into subfolders by extension (`Görseller`, `Belgeler`, `Arşivler`, `Kod`, `Müzik`, `Videolar`, `Diger`, plus any custom categories). Defaults to a dry-run preview; pass `--uygula` to move files.
- **`index.html`** — Single-file browser utility featuring a 25/5 focus timer and a `localStorage`-backed task list (no server or build step required).
- **`csv_temizle.py`** — Cleans CSV files by stripping whitespace, dropping blank rows, and deduplicating records into a `*_temiz.csv` output file.

## Usage

```bash
# Preview folder cleanup (no files moved)
python temizle.py "path/to/test_folder"

# Apply folder cleanup
python temizle.py "path/to/test_folder" --uygula

# Clean a CSV file
python csv_temizle.py "path/to/sample.csv"

Safety Notes
No files are deleted by these scripts; temizle.py skips existing target filenames instead of overwriting them.

Test on a dummy folder before running --uygula on important directories.

License
MIT License.
