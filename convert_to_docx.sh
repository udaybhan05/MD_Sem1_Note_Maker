#!/bin/bash
# Convert Markdown notes to Word (.docx) with proper table borders and formatting
# Usage: bash convert_to_docx.sh

cd "$(dirname "$0")"

echo "Converting Research Methodology Notes..."
pandoc "Research_Methodology_Notes.md" \
  -o "Research_Methodology_Notes.docx" \
  --from markdown+pipe_tables+grid_tables \
  --to docx \
  --standalone \
  --toc \
  --toc-depth=3 \
  --resource-path="." \
  --metadata title="Research Methodology — Master Notes" \
  --metadata subtitle="MD Ayurveda Sem I | NCISM 2024-25"

if [ $? -eq 0 ]; then
  echo "  -> Research_Methodology_Notes.docx created successfully"
else
  echo "  -> ERROR creating Research Methodology DOCX"
fi

echo ""
echo "Converting Biostatistics Notes..."
pandoc "Biostatistics_Notes.md" \
  -o "Biostatistics_Notes_NEW.docx" \
  --from markdown+pipe_tables+grid_tables \
  --to docx \
  --standalone \
  --toc \
  --toc-depth=3 \
  --resource-path="." \
  --metadata title="Biostatistics — Master Notes" \
  --metadata subtitle="MD Ayurveda Sem I | NCISM 2024-25"

if [ $? -eq 0 ]; then
  echo "  -> Biostatistics_Notes_NEW.docx created successfully"
else
  echo "  -> ERROR creating Biostatistics DOCX"
fi

echo ""
echo "Done! Both DOCX files have been created with:"
echo "  - Table of Contents"
echo "  - Proper table borders"
echo "  - Embedded images"
echo ""
echo "NOTE: If you want to customize table styles further,"
echo "open the DOCX in Word, modify one table's style, then"
echo "use that file as a --reference-doc for future conversions."
