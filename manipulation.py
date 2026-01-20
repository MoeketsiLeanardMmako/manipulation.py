# Ask the user to Enter a sentence
str_manip = input("Enter a sentence: ")

#1. Calulate and display the length of the sentence
print(len(str_manip))
      
#2. Find the last letter and replace all its occurrences with '@'
last_letter = str_manip(-1)
replaced_str = str_manip.replace(last_letter, "@")
print(replaced_str)

#3. print the last 3 characters backwards
last_three_backwards = str_manip[-3][::-1]
print(last_three_backwards)

#4. Create a five-letter word from the first three and last two characters
five_letter_word = str_manip[:3] + str_manip[-2:]
print(five_letter_word)