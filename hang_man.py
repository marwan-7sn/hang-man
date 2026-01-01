import random

words=["car","office","mobile"]

word_random = random.choice(words)
indix = []

#اعرض مسافات نفس عدد الحروف 

for letter in word_random :
		indix.append("_") 
print(''.join(indix))
tries = 6
while "_" in indix and tries > 0 :

#اطلب من المستخدم يخمن
	

	guess = input (" please guess a letter : \n").lower()
	

#لو الحرف صحيح بدل ال مسافات بال حرف 
	for  position in  range(len(word_random)) :
		if word_random[position] == guess :
			indix[position] = guess
			print(indix)
			print(f" you have {tries} more tries")	   
		

	if guess not in word_random :

			tries -= 1
			print(f"you have {tries} more ")
			print(indix)
   


if tries == 0 :
	print("\n ******* YOU LOSE ******** \n")
	
	
	print("""
		
=========		  
  O   |
 /|\  |
 / \  |
      |
=========
		
		
		
		""")


else :
	print("""

		****** YOU WIN *******

		""")   