
class notes:  # teacher 
    
    def goodnote(self):
        self.notes =  "My handwriting is good"  
        self.understanding="i have good information"
        print("My handwriting is good")
        
        
class absent(notes):
    
     def mynotes(self):
        print("I have good notes")
        print(self.understanding)
        
venkatesh=absent()
venkatesh.goodnote() # teacher 
venkatesh.mynotes()  #venkatesh
