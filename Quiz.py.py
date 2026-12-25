import json
import random

def run_quiz(questions):
    random.shuffle(questions)
    score=0
    for q in questions:
        print(q["question"])
        for opt in q["options"]:
            print(opt)
        ans=input("Your answer(A/B/C/D):").strip().upper()
        if ans==q["answer"]:
            print("Correct!")
            score+=1
        else:
            print(f"Wrong! Correct answer was {q['answer']}")
    return score

def load_question():
    with open("Quiz.json","r") as f:
        return json.load(f)

def show_menu():
    print("Hello player. Welcome to our quiz site.")
    print("""1. Start Quiz
2. View High Score
3. Exit""") 

def load_high_score():
    try:
        with open("score.json","r") as f:
            data = json.load(f)
            return data.get("high_score",0)
    except FileNotFoundError:
        return 0

def save_high_score(score):
    with open ("score.json","w")as f:
        json.dump({"high_score":score},f)
        
high_score=load_high_score()

questions = load_question()

while True:
    
    show_menu()
    a=input("Enter your option(1,2,3):").strip()
    if a=="1":
        chosen=input("Enter the subject you want quiz on(Physics, Chemistry, Maths or All):").strip()
        if chosen.lower() == "all":
            filtered = questions
        else:
            filtered=[q for q in questions if q["subject"].lower()==chosen.lower()]
        if not filtered:
            print(f"No questions were found for {chosen}.")
        else:
            final_score = run_quiz(filtered)
            print(f"Your score: {final_score}/{len(filtered)}")
            if final_score > high_score:
                high_score = final_score
                save_high_score(high_score)
                print("New high score is saved successfully.")
        
        
    elif a=="2":
        print(f"High score:{high_score}")
    elif a =="3":
        print("Exiting")
        break
    else:
        print("The number is not valid.")

        
     
   


