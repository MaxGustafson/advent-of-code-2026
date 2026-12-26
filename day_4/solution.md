
Part 1 basic solution in psuedocode

1. l = len(input)
2. input_set = set(input) #Create possible values to replace ? with
3. set patter_length = 1 #First see if patter length 1 can create a repeating pattern
4. is patter_length == l? if yes return patter_length #No subpattern can be repeated
5. split input_str into sub_lists of length pattern_length + potential remainder
6. set pattern = sub_strings[0] #pick the first sub string of length patter_length
6. Iterate by replacing ? with values from input_set
7. are all subsequent sub list a subset of pattern? If yes return patter_length #solved
8. if no set patter_length+=1 and goto 4

Part 2
From: https://notes.hamatti.org/technology/advent-of-code/2026/day-4
The main function checks for a single substring length and receives the barcode chopped into segments of that length. For example, if we have barcode o??v???y and we’ve chopped it into segments of 2, this function would receive ['o?', '?v', '??, ?y'].

Starting from the first one, it checks if it’s equal to the next one on the list ('o?' and '?v') and if they match, combines them into 'ov' by replacing wildcards with corresponding characters from each other. Then it checks that new pattern against the next one and so forth.