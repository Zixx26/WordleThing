import os
from tkinter import *

script_path = os.path.dirname(__file__) #// gets the file path that this script is in
# join joins these two file paths into one 
inputfile_path = os.path.join(script_path,"validwordlewords.in")
outputfile_path = os.path.join(script_path,"answer.out")


fin = open(inputfile_path,"r")
fout = open(outputfile_path,"w")



FinList = list(fin)



'''
def wordssetup():
    Y = input("input words in yelow like this:abc :").strip() #// for words in yellow
    G = input("input words in green like this:a_b_a :only 5 digits space or _ is fine :").strip() #// for words in green
    while len(G)!=5 and len(G)!=0:
        G = input("input words in green like this:a_b_a :only 5 digits space or _ is fine :").strip() 
        
    return [list(Y),list(G)]


YellowWords, GreenWords = wordssetup()
'''

def wordle_check():

    GreenWords = list(entry1.get().strip().lower())
    YellowWords = list(entry2.get().strip().lower())
    GrayWords = list(entry3.get().strip().lower())

    if len(GreenWords)==5 or len(GreenWords)==0 and len(YellowWords)!=0 and len(GrayWords)!=0:pass #//
    else:return "no"
    text.delete('1.0',END)    
   
    #entry1.delete(0,END)
    #entry2.delete(0,END)

    #// this if statement is for if the user has not sent any green words 
    #// note to self allways write to List1 because i will start the writing loop with it


    #FinList = list(fin)

    #print(FinList)
    List1 = []
    List2 = []


    if len(GreenWords)!=0:
        passingcount = 5 #// used to store acsepteble amount of matches
        for i in GreenWords:
            if i == "_" or i ==" ":passingcount-=1

        for i in range(len(FinList)-1,-1,-1):
            sswich = 0 #// used to store how many matches of the current word resets to 0 when moving to the next word

            for j in range(len(FinList[i].strip())):
                if GreenWords[j] == FinList[i].strip()[j]:sswich+=1
            
            if sswich == passingcount: List1.append(FinList[i].strip())

            
    else:
        for i in range(len(FinList)-1,-1,-1):
        
            swich1 = False
            for j in FinList[i].strip():
                if YellowWords[-1] == j:swich1 = True
                    
            if swich1 == True: List1.append(FinList[i].strip())
                
            
        
        YellowWords.pop(-1)
                         


    #print(YellowWords)

    switch2 = True
    """
    def the_check(Words:list,WhenMach:bool,WhenStart:bool):
        while len(Words)!=0:
            if switch2:
                for i in range(len(List1)-1,-1,-1):
            
                    swich1 = WhenStart
                    for j in List1[i]:
                        if Words[-1] == j:swich1 = WhenMach
                        
                    if swich1 == True: 
                        List2.append(List1[i])

                    List1.pop(i)
            else:
                for i in range(len(List2)-1,-1,-1):
            
                    swich1 = WhenStart
                    for j in List2[i]:
                        if Words[-1] == j:swich1 = WhenMach
                        
                    if swich1 == True: 
                        List1.append(List2[i])

                    List2.pop(i)

            Words.pop(-1)
            switch2 = not switch2
    """
    
    while len(YellowWords)!=0:
        if switch2:
            for i in range(len(List1)-1,-1,-1):
        
                swich1 = False
                for j in List1[i]:
                    if YellowWords[-1] == j:swich1 = True
                    
                if swich1 == True: 
                    List2.append(List1[i])

                List1.pop(i)
        else:
            for i in range(len(List2)-1,-1,-1):
        
                swich1 = False
                for j in List2[i]:
                    if YellowWords[-1] == j:swich1 = True
                    
                if swich1 == True: 
                    List1.append(List2[i])

                List2.pop(i)

        YellowWords.pop(-1) 
        switch2 = not switch2
    
    
    #the_check(YellowWords,True,False)

    while len(GrayWords)!=0:
        if switch2:
            for i in range(len(List1)-1,-1,-1):
        
                swich1 = True
                for j in List1[i]:
                    if GrayWords[-1] == j:swich1 = False
                    
                if swich1 == True: 
                    List2.append(List1[i])

                List1.pop(i)
        else:
            for i in range(len(List2)-1,-1,-1):
        
                swich1 = True
                for j in List2[i]:
                    if GrayWords[-1] == j:swich1 = False
                    
                if swich1 == True: 
                    List1.append(List2[i])

                List2.pop(i)

        GrayWords.pop(-1) 
        switch2 = not switch2
        
        
    print(List1+List2)
    for i in List1+List2:
        fout.write(i+"\n")
    
    text.insert('1.0',List1+List2)
    

#-----------------------------------------------------------------------------------------------


window = Tk()

window.config(bg="#000000")




entry1 = Entry(window)
entry1.config(font=("Ink Free",25))
entry1.config(bg="#008000")
entry1.pack()

entry2 = Entry(window)
entry2.config(font=("Ink Free",25))
entry2.config(bg="#FFFF00")
entry2.pack()

entry3 = Entry(window)
entry3.config(font=("Ink Free",25))
entry3.config(bg="#494949")
entry3.pack()

submit = Button(window,text="submit",command=wordle_check)
submit.pack()


text = Text(window,
            height=20,
            width=50,
            padx=20,
            pady=20,)
text.pack()

window.mainloop()








