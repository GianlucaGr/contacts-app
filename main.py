from contact_class import Contact

def main():
    contact_list = [] #Load_from json
    
    while True:
        
        print("\n")
        print("Contacts")
        print(" ")
        print("1-Add a new contact")
        print("2-View contacts")
        print("3-Edit a contact")
        print("4-Find a contact")
        print("5-Delete a contact")
        print("6-Exit")
        print(" ")
        
        try:
            entry = int(input("Choose one option: "))
        
        except ValueError:
            print("Enter a number please")
            continue

        after_entry(entry,contact_list)

def after_entry(option:int,contact_list:list):
    
    if option == 1: # add a new contact, If it already exists, dont add it
        
        name = input("Enter a name: ")
        
        try:
            phone = int(input("Enter a phone number: "))
        except ValueError:
            print(" ")
            print("Enter a valid number!")
            return
        
        if person_exist(phone,contact_list):
        
            person = Contact(name,phone)
            contact_list.append(person)
            print(" ")
            print("Contact correctly saved!")
            
        else:
            print("The contact already exists")
            return
        
def person_exist(phone:int,contact_list:list)->bool:
    for person in contact_list:
        if person.phone == phone:
            return False
    return True
main()