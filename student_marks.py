#student marks analysis project
#store student names and marks
students={
    "neeraja":85,
    "siri":90,
    "dhara":45,
    "sneha":75,
    "aishu":30
}
#display heading
print("STUDENT MARKS ANALYSIS")
print("----------------------")
#calculate total marks
total=0
for name,marks in students.items():
    total=total+marks
    if marks>=35:
        result="pass"
    else:
        result="fail"
    print(name,marks,result)
    #calculate average
    average=total/len(students)
    #find highest and lowest marks
    highest=max(students,key=students.get)
    lowest=min(students,key=students.get)
    #display final results
    # print("-------------------")
    print("Total marks:",total)
    print("average marks:",average)
    print("highest marks:",highest,students[highest])
    print("lowest marks:",lowest,students[lowest]) 