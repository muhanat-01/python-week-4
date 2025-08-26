# File Read & Write Challenge 🖋️
# Reads input.txt, modifies it, and writes to output.txt

try:
    # Open the input file in read mode
    with open("input.txt", "r") as infile:
        lines = infile.readlines()

    # Modify content (Example: add line numbers)
    modified = [f"{i+1}: {line}" for i, line in enumerate(lines)]

    # Write the modified content to output.txt
    with open("output.txt", "w") as outfile:
        outfile.writelines(modified)

    print("✅ File has been read, modified, and written to output.txt")

except FileNotFoundError:
    print("❌ The file 'input.txt' was not found.")
except Exception as e:
    print("⚠️ An error occurred:", e)
