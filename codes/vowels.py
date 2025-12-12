     String = input( “Enter a string: ” ) . lower()
       Vowels = ‘ aeiou ’
Count = sum(1 for char in string if char in vowels)
Print(“Number of vowels:”,  count)

