import json

data = {
    "name": "Areen Nayak",
    "course": "Python Week 3",
    "topics": ["File Handling", "Pandas", "Matplotlib", "JSON"]
}

# Write JSON file
with open("week3_data.json", "w", encoding='utf-8') as file:
    json.dump(data, file, indent=4)
print("✅ JSON file created successfully!")

# Read JSON file
with open("week3_data.json", "r", encoding='utf-8') as file:
    loaded_data = json.load(file)
print("\n📖 Data read from JSON file:")
print(json.dumps(loaded_data, indent=4))
