from tkinter import *
from random import *

root=Tk()
root.geometry("500x500")
root.title("Math Quiz")

q=StringVar()
ans=StringVar()
#q= str(n1)+"+"+str(n2)
#ans=(n1+n2)

def genarateQuestion():
    global q,ans
    n1=randint(1,20)
    n2=randint(1,20)
    op=choice(['+','-','*'])
    q.set(str(n1)+op+str(n2))
    ans.set(eval(q.get()))
    qLabel=Label(root,text=q.get(),font=("Times New Roman",20))
    qLabel.grid(row=1,column=0)
def check():
    if str(ans.get()) == givenAnswer.get():
        #print("Your Answer is Correct.")
        resultLabel=Label(root,text='Your Answer is Correct.',font=("Times New Roman",20),fg='Green')
        resultLabel.grid(row=3,column=0)
    else:
        #print("Your answer is Incorrect.")   
        resultLabel=Label(root,text='Your Answer is Incorrect.',font=("Times New Roman",20),fg='Red')
        resultLabel.grid(row=3,column=0) 

    genarateQuestion()


genarateQuestion()
givenAnswer= StringVar()
#user interface
headingLabel=Label(root, text="Let's Solve the Quiz ",font=('Times New Roman',20))
headingLabel.grid(row=0,column=0)

qLabel=Label(root,text=q.get(),font=("Times New Roman",20))
qLabel.grid(row=1,column=0)

answerEntry=Entry(root,font=("Times New Roman",20),textvariable=givenAnswer)
answerEntry.grid(row=2,column=0)

submitButton=Button(root,text='Submit',font=("Times New Roman",15),command=check)
submitButton.grid(row=2,column=2)

root.mainloop()