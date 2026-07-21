def checkGrade(mark) :
    if mark<0 or mark>100:
        print("Invalid mark")
        return
    if mark>=90 and mark<=100 :
        print("Grade A") 
    elif mark>=80 and mark<=89 :
        print("Grade B")    
    elif mark>=70 and mark<=79 :
        print("Grade Ccls" \
        "") 
    elif mark>=60 and mark<=69:
        print("Grade D")    
    elif mark<60:
        print("Grade E")    

mark = int(input("Enter the student's mark (0-100): "))

checkGrade(mark)       
