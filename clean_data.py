# Read the messy scraped data
with open("knowledge_base.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

clean_lines = []
seen = set()

for line in lines:
    line = line.strip()
    # Keep only lines that are actual sentences (longer than 40 characters)
    # and remove any duplicate lines
    if len(line) > 40 and line not in seen:
        clean_lines.append(line)
        seen.add(line)

# Save the clean data to a new file
with open("clean_knowledge_base.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(clean_lines))

print(f"✨ Data Organized! Original lines: {len(lines)}, Clean lines: {len(clean_lines)}")
