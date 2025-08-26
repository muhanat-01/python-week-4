# Error Handling Lab 🧪
# Ask user for a filename and handle possible errors

filename = input("Enter the filename: ")

try:
    with open(filename, "r") as f:
        content = f.read()
        print("\n📂 File Content:\n")
        print(content)

except FileNotFoundError:
    print(f"❌ Sorry, the file '{filename}' does not exist.")
except PermissionError:
    print(f"🚫 You don't have permission to read '{filename}'.")
except Exception as e:
    print("⚠️ An unexpected error occurred:", e)
