# Install GIMP
# sudo apt install -y gimp

# Re-encode each TIFF to a clean PNG using GIMP batch mode
for f in hp-*.tif; do
  base="${f%.tif}"
  gimp -i -b "(let* ((img (car (gimp-file-load RUN-NONINTERACTIVE \"$f\" \"$f\")))
                     (lyr (car (gimp-image-get-active-layer img))))
                (file-png-save-defaults RUN-NONINTERACTIVE img lyr (string-append \"$base\" \".png\") (string-append \"$base\" \".png\"))
                (gimp-image-delete img))" -b "(gimp-quit 0)"
done

# OCR the PNGs straight to PDFs and merge
for p in hp-*.png; do tesseract "$p" "${p%.png}" -l deu+eng pdf; done
pdfunite hp-*.pdf my_2010_searchable.pdf
