from contact_class import Contact

def main():
    contact_list = [] #Load_from json
    
    while True:
    
        print("\nHome")
        print("\n1-Add a new contact")
        print("2-View contacts")
        print("3-Edit a contact")
        print("4-Find a contact")
        print("5-Delete a contact")
        print("6-Exit")
        
        try:
            entry = int(input("\nChoose one option: "))
        
        except ValueError:
            print("\nEnter a number please")
            continue

        after_entry(entry,contact_list)

def after_entry(option:int,contact_list:list):
    
    if option == 1: # add a new contact, If it already exists, dont add it
        
        name = input("\nEnter a name: ")
        
        phone = valid_int("\nEnter a phone number: ")
        
        if phone_exist(phone,contact_list):
            print("\nTHE CONTACT ALREADY EXIST")
            return
        
        person = Contact(name,phone)
        contact_list.append(person)
        print("\nCONTACT CORRECTLY SAVED!")
            
    if option == 2:
        print("\nContacts\n")
        show_contacts(contact_list)
        
    if option == 3:
        edit_id = valid_int("\nEnter the id contact to edit:")
        edit_contact(contact_list,edit_id)

def edit_contact(contacts:list,edit_id:int):
    for c in contacts:
        if c.id == edit_id:
            new_name = input("Enter a new name(leave empty to keep current): ") 
            new_phone = input_void_int("Enter a new phone(leave empty to keep current): ")
            
            if new_name != "":
                c.name = new_name
                
            if new_phone is not None:
                c.phone = new_phone
                
            print("\nTHE CONTACT CORRECTLY EDITED!")
            return

    print("\nTHE CONTACT DOESNT EXIST")
def show_contacts(contacts:list):
    for c in contacts:
        print(f"{c.id}-{c.name} Phone: {c.phone}")
def phone_exist(phone:int,contact_list)->bool:
    for person in contact_list:
        if person.phone == phone:
            return True
    return False
def valid_int(msg: str) -> int:
    """
    valid an input int. 
    if it is not an int, run it until it is
    """
    
    while True:
        try:

            return int(input(msg))
        except ValueError:
            print("\nENTER A VALID NUMBER!")
            
def input_void_int(msg: str): #only use when a int input can be empty
    while True:
        value = input(msg)

        if value == "":
            return None

        try:
            return int(value)
        except ValueError:
            print("ENTER A VALID NUMBER!")
main()
