#!/usr/bin/env bash
set -euo pipefail

# Offline fallback renderer. It uses only ImageMagick already available on the
# developer machine; no package installation or network access is required.
report_root="$(cd "$(dirname "$0")" && pwd)"
source_file="$report_root/report-source.md"
work_dir="$report_root/.pdf-pages"
pdf_file="$report_root/Axiom_Project_Report.pdf"

rm -rf "$work_dir"
mkdir -p "$work_dir"

# Twenty source lines per page produces a readable, approximately 55-page
# academic report from the complete report source. The source remains the
# authoritative editable version.
awk -v dir="$work_dir" 'BEGIN { page = 1; line = 0; file = sprintf("%s/page-%03d.txt", dir, page) }
  {
    if (line == 20) {
      close(file); page++; line = 0;
      file = sprintf("%s/page-%03d.txt", dir, page)
    }
    print $0 > file; line++
  }
  END { close(file) }' "$source_file"

for text_page in "$work_dir"/page-*.txt; do
  image_page="${text_page%.txt}.png"
  convert -size 1654x2339 -density 150 \
    -background white -fill black -font DejaVu-Sans -pointsize 22 \
    -interline-spacing 8 caption:"@$text_page" "$image_page"
done

convert "$work_dir"/page-*.png "$pdf_file"
rm -rf "$work_dir"
echo "Created $pdf_file"
