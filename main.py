from rich.console import Console  
console=Console()
questions={
            "TECHNOLEGY":[("whats the best CMS",["A:wordpress","B:Joomla","D:yasna"],"A")],
            "LANGUAGES":[("whats the best programing language",["A:hyml","B:css","D:java"],"B")],
            "TEACHER":[("whats the best profesor in radin?",["A:yadolahi","B:ghorbani","D:yadolahi2"],"A")]
            }
def categories():
    for category in questions.keys():
         print(category)
  
    while True:
        user_choice=input("choose your categories").upper()
        if  user_choice in questions:
            return user_choice
        else:
            print( "Invalid category" )
def show_menu():
    user_input:str=input("do you want to start?").strip().lower()
    if user_input=="yes":
        return True
    elif user_input == "no":
        console.print("Exiting the quiz.Goobye!",style="yellow on black")
        exit()
    else:
        console.print("Invalid input",style="red on. white")
def play_quiz():
    selected_category=categories()
    score=0
    BUNES=20
    PENALTY=3
    user_corrects=0 
    for qus,opts,ans in questions[selected_category]:
                    print(qus)
                    for opt in opts:
                        console.print(opt,style="magenta on black")
                    user_answer: str =input("your choice:").strip().upper()
                    if user_answer == ans:
                        console.print("Correct!",style="blue on lightblueرخ")
                        score+=BUNES
                        user_corrects+=1
                    else:
                        console.print("Incorrect",style="Red on white")
                        score-=PENALTY
    return score,user_corrects,selected_category
def show_result(score,user_corrects,selected_category):
     console.print(f"youe fainal score is:{score}",style="orenge on yellow")
     console.print(f"your answerd{user_corrects}",style="pink on blue")
     console.print(f"percentage:{user_corrects/len(questions[selected_category])*100}",style="black on. white")         

while True:
     
     if show_menu():
          break

score, user_corrects ,selected_category= play_quiz()
show_result(score, user_corrects,selected_category)
