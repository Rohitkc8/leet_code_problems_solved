class Solution:
    def secondHighest(self, s: str) -> int:
        largest=-1
        second_largest=-1
        for i in s:
            if i.isdigit():
                num=int(i)
                if num>largest:
                    second_largest=largest
                    largest=num
                elif largest>num>second_largest:
                    second_largest=num

        return second_largest
   
                
        
