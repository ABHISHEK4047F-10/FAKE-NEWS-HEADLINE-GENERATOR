import random

# ------------------ SUBJECTS ------------------
subjects = [
    "Abhishek",
    "Shivam",
    "Ankit",
    "Kunal",
    "Shubham",
    "Swapnil",
    "Neha",
    "Atul",
    "Prajwal",
    "Siddhesh",
    "Anand",
    "Rohan",
    "Nitesh",
    "Mukesh Ambani",
    "Virat Kohli",
    "Narendra Modi",
    "Yogi Adityanath",
    "Amit Shah",
    "Group of monkeys",
    "Autoriksha wale chacha",
    "Mumbai city",
    "Raju tea store"
]

# ------------------ ACTIONS ------------------
actions = [
    "dancing on stage",
    "swimming on road",
    "drinking 12 cups of tea",
    "not coming by autoriksha",
    "sitting on the floor",
    "doing nothing",
    "asking what are you doing",
    "drinking banti babli",
    "wearing earphones",
    "listening music on speaker",
    "dancing on chair",
    "using computer and mobile",
    "laptop not working",
    "reading book without seeing",
    "using phone to other girls",
    "coming office on first day",
    "paying money but not showing",
    "playing cricket on PC",
    "making tea without water",
    "coming office late",
    "not coming office on time",
    "bad behavior"
]

# ------------------ PLACES ------------------
places = [
    "Mumbai local train",
    "Diva traffic signal",
    "Navi Mumbai temple",
    "Ghansoli water tank",
    "Thane dance floor",
    "Chemtech office",
    "Salary office",
    "Khandala gufa",
    "Grant Road station",
    "Ghatkopar gali",
    "Banti Babli store Diva",
    "Kopar bridge",
    "Kirana store Mumbai Central",
    "Tak Tak Go Go Thane",
    "Gorakhpur UP",
    "Red Fort",
    "Ganga ghat",
    "Ayodhya nagari",
    "During IPL match",
    "Inside the parliament",
    "Plate of samosa",
    "100 gulab jamuns",
    "Tata Salt – Desh ka namak",
    "Coconut oil"
]

# ------------------ USER ADD INPUT ------------------
print("\n📢 ADD YOUR OWN WORDS (Optional)")

if input("Do you want to add your own Subject? (yes/no): ").lower() == "yes":
    subjects.append(input("Enter subject: "))

if input("Do you want to add your own Action? (yes/no): ").lower() == "yes":
    actions.append(input("Enter action: "))

if input("Do you want to add your own Place? (yes/no): ").lower() == "yes":
    places.append(input("Enter place: "))

# ------------------ FILE NAME ------------------
FILE_NAME = "fake_news_headlines.txt"

# ------------------ HEADLINE GENERATOR ------------------
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place = random.choice(places)

    headline = f"🚨 BREAKING NEWS: {subject} {action} at {place}"
    print("\n" + headline)

    # 🔹 SAVE TO TXT FILE
    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write(headline + "\n")

    user_input = input("\nDo you want another headline? (yes/no): ").strip().lower()
    if user_input == "no":
        break

print("\n🙏 THANK YOU FOR USING FAKE NEWS HEADLINE GENERATOR.")
print(f"📁 Headlines saved in '{FILE_NAME}'")
