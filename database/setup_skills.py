
from database.db import add_master_skill, create_tables

# Ensure database and tables exist
create_tables()

print("\n===== MASTER SKILLS SETUP =====")
  
while True:

    skill_name = input("\nEnter skill name (or type 'exit' to finish): ")

    if skill_name.lower() == "exit":
        break

    category = input("Enter skill category: ")

    if not skill_name.strip() or not category.strip():
        print("Skill name and category cannot be empty!")
        continue

    add_master_skill(skill_name.strip(), category.strip())

    print(f"'{skill_name}' added successfully!")

print("\nMaster skills setup completed!")
