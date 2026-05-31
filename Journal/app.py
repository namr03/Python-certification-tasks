from database import add_entry, get_entries,create_table

menu = """Please select one of the following options:
1) Add new entry for today.
2) View Entries.
3) Exit.


Your Selection:"""

Welcome = "Welcome to the Today's Entries"


def prompt_new_entry():
    entry_content = input("What would you like to add to today's entries? ")
    entry_date = input("Enter the date for this entry (DD-MM-YYYY): ")
    add_entry(entry_content, entry_date)

def view_entries(entries):
    for entry in entries:
        print(f"{entry[0]}\n{entry[1]}\n\n")

print(Welcome)
create_table()
while (user_input := input(menu)) != "3":
    if user_input == "1":
        prompt_new_entry()
    elif user_input == "2":
        view_entries(get_entries())
    else:
        print("Invalid option, please try again!")
