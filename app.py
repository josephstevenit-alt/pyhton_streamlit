class login:  # class create 
    def __init__(self,name,age,mob):  #method
        self.name = name
        self.age = age
        self.mob = mob
        
    def login_card(self):
        print(f"your name is {self.name} age {self.age}")
        
        
    def mobile(self):
        print(f"account name {self.name} our mobile number {self.mob}")        #||constrain
        
        
        
l1=login("joseph",34,9043409645)    #  object calling 
l1.login_card()
l1.mobile()     
        
            
        
    
    
  




