# write a program to fill in a letter template given below with name and date

letter = ''' Dear <|Name|>,
        you are selected!
        <|Date|> '''
name = input("Enter Name : ")
date = input("Enter Date : ")

print()
print(letter.replace("Name",name).replace("Date",date))