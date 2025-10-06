input_file = "FamilyFeud_S1980E15_en_cc.txt"
output_file = "FamilyFeud_S1980E15_en_cc.vtt"

with open(input_file, 'r') as txt, open(output_file, 'w') as vtt:
    vtt.write("WEBVTT\n\n")  # Required header for .vtt

    for line in txt:
        # Replace comma with dot in timecode lines
        if '-->' in line:
            line = line.replace(',', '.')
        vtt.write(line)
