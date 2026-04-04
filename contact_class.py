class Contact:
    id_count = 1
    def __init__(self, name:str, phone:int, id:int=None):
        self.name = name
        self.phone = phone
    
        if id == None:
            self.id = Contact.id_count
            Contact.id_count += 1
        else:
            self.id = id

            if id >= Contact.id_count:
                Contact.id_count = id + 1
    
    def __repr__(self):
        return f"{self.id} - {self.name} - {self.phone}"

    def to_dict(self)-> dict:
        return{
            "name" : self.name,
            "phone" : self.phone,
            "id" : self.id
        }
    
    @classmethod
    def from_dict(cls,data):
        return cls(
            data["name"],
            data["phone"],
            data["id"]
        )   