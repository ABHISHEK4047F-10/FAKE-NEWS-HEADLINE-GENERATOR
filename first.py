#1 import random the random modul
import random
#create subject (names )
subjects = [
"Abhoshek",
"Shivam",
"Ankit",
"Kunal",
"Shubham,"
"Swapnil",
"Neha",
"Atul",
"Prajwal",
"Shiddhesh",
"Anand",
"Rohan",
"NItesh",
"Mukesh ambani",
"virat kohli",
"Narendra modi",
"Yogi Adhityanath",
"Amitshah",
"Group of monkey",
"Autoriksha wale chacha",
"Mumbai city ",
"Raju tea store"
]

Actions =[
"dance on stage",
"swimming road",
"12 cup of tea",
"not come autoriksha",
"seat on the floor",
"not do anything ",
"what are you donig",
"drink banti babli",
"wear earphone ",
"lissin music on spkeeer",
"dance on the chair",
"use computer and mobile ",
"leptop not working ",
"reading book but not see",
"using phone to other girls",
"come office on first day",
"pay money but not show",
"playing cricket on the pc",
"make tea but not use watter",
"commeng office lete ",
"not come office on the time ",
"bad girls"
]

places =[
    "mumbai loacl train ",
    "diva traffic signal",
    "navi mumbhai tempals",
    "ghansoli watter tank",
    "thane dance ",
    "chemtech office jobs",
    "office sallary nnot come ",
    "kandala gufa ",
    "grant road station ",
    "ghatkopar gali",
    "banti babli store diva",
    "kopar ke upar",
    "kirana store mumbai central",
    "tak tak go go thane ",
    "gorakhpur up ",
    "at red fort",
    "at ganga ghat",
    "ayodhya nagari",
    "during ipl match",
    "inside the parliment",
    "plate of samossa ",
    "gulab jamun 100 picess",
    "tata salt duniya ki san",
    "coconet oil"
]


while True:
    subject = random.choice(subjects)
    Action = random.choice(Actions)
    place = random.choice(places)

    headline = f" BRAKING NEWS: {subject} {Action} {place}"
    print("\n"+ headline)

    user_input = input("\n do you want another headline ? (yes/no)").strip().lower()
    if user_input == "no":
        break
print ("\ THANK YOU USING FAKE NEWS HEADLINE GENERATOR . HAVE A FUN DAY" )   