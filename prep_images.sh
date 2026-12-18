#!/bin/bash
# macOS only (uses sips). Usage: bash prep_images.sh /path/to/your/pictures
SRC="${1:-.}"; OUT="assets/img"; mkdir -p "$OUT"
conv(){ if [ -f "$SRC/$1" ]; then sips -s format jpeg -s formatOptions 80 -Z 1600 "$SRC/$1" --out "$OUT/$2" >/dev/null && echo "ok   $1 -> $2"; else echo "MISSING $1"; fi; }
conv microbeseverywhere.jpg everywhere.jpg
conv gut_shem.jpg humans_scheme.jpg
conv human_foto.png humans_photo.jpg
conv plants_shem.jpg plants_scheme.jpg
conv plants_foto.png plants_photo.jpg
conv soil_picture.png soil_photo.jpg
conv ocean_shem.jpg ocean_scheme.jpg
conv oceaan_foto.png ocean_photo.jpg
conv permafrost_shem.jpg permafrost_scheme.jpg
conv permafrost_foto.png permafrost_photo.jpg
conv cave_shem.jpg caves_scheme.jpg
conv sediment_shem.jpg mud_scheme.jpg
conv sediemt_soil_foto.png mud_photo.jpg
conv sympois_shem.jpg sympoiesis_scheme.jpg
conv berlin_oslo_shem.jpg path_scheme.jpg
conv joseevanet_photo.png jossavannet_photo.jpg
du -sh "$OUT"
conv ageDNA_shem.jpg dna_damage_scheme.jpg
