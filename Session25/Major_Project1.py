try:
    marks=[]
    
    #taking marks for 3 subjects
    for i in range(1,4):
        input_mark=float(input(f"Enter marks for subject {i}: "))
        marks.append(input_mark)
        
        #Calculating average score
        average=sum(marks)/3
        
        if average>=90:
            grade="A"
        elif average>=75:
            grade="B"
        elif average>=50:
            grade="C"
        else:
            grade="Fail"
        
    print("---------Final Result--------")
    print("Marks:",marks)
    print("Average:",average)
    print("Grades:",grade)

except ValueError:
    print("Error: Please enter valid numerical marks!")
    