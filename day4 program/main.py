from pathlib import Path

# Create a function
def read_faq(path):

    sections = []

    # Read the file
    with open(path, "r") as file:
        lines = file.readlines()

    title = ""
    answer = []

    # Read each line
    for line in lines:

        line = line.strip()

        # Check heading
        if line.startswith("## "):

            if title:
                sections.append({
                    "title": title,
                    "answer": answer
                })

            title = line.replace("## ", "")
            answer = []

        elif line and not line.startswith("#"):
            answer.append(line)

    # Store the last section
    if title:
        sections.append({
            "title": title,
            "answer": answer
        })

    return sections


# File path
path = Path(__file__).parent / "data" / "faq.md"

# Call function
result = read_faq(path)

# Print headings and first answer
for item in result:

    print("Heading:", item["title"])
    print("Answer:", item["answer"][0])
    print()