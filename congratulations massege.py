# length of string
x = " Congratulations for your brilliant success"
print(len(x))

#slicing
print(x[3:10:21])

#indexing
y = "Congratulations"
print(y[3])
print(y[8])

#concatenation
print(x)
#reverse a string 
#input a word 
text = str(input("Enter a string :"))
#Reverse String
#using step values as -1 to iterate in reverse
revText = text[:: -1]
text = revText
print("Reverse of Given String is:")
print(text)
