print("Welcome! to a Quiz_Game: ")
score=0
question1= input("Q: 1 What is the value of π?").lower()
if question1=="3.14":
    print("Very good! your answer is True!")
    score+=1
else:
    print("Wrong answer! the true answer is 3.14")
question2=input("Q: 2what is the first month of islamic calender!").lower()
if question2== "muharram":
    print("Nice ! your answer is True!")
    score+=1
else:
    print("Wrong answer! the true answer is Muharram")
question3=input("Q:3 During which month do Muslims fast from dawn to sunset?").lower()
if question3=="ramdan":
    print("welldone! your answer is true!")
    score+=1
else:
    print("Wrong answer! the true answer is Ramdan")
question4=input("Q: Which city is known as the birthplace of Prophet Muhammad (ﷺ)?").lower()
if question4=="makkah":
    print("Amazing! your answer is true!")
    score+=1
else:
    print("wrong answer! the true answer is Makkah")
question5=int(input("Q: How many daily prayers (Salah) are obligatory in Islam?")).lower()
if question5=="5":
    print("weldone! your answer is true!")
    score+=1
else:
    print("wrong answer! the true answer is 5")    


print(f"your total answer  is true: {score}/5")    









