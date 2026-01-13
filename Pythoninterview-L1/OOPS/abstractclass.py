


from abc import ABC, abstractmethod

class notes(ABC):  # teacher not giving notes 
    
    @abstractmethod
    def goodnote(self):
        pass
        
        
class student(notes):
    
     def goodnote(self):
        print("student have good notes")

        
venkatesh=student()
venkatesh.goodnote() # deepak
