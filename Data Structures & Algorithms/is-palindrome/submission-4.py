class Solution:
    def isPalindrome(self, s: str) -> bool:
        news = ""
        for i in s:
            if i.isalnum():
                news += i.lower()
        if news[0::] == news[::-1]:
            return True
        else: 
            return False


           
            
            
            
                
        
  

        