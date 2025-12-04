print("Hello! Can I know your name? : ")

name = input()

print("How are you doing today, " + name + "? : ")

mood = input().lower()

if mood == "good" or mood == "great" or mood == "fantastic":
    print("That's wonderful to hear, " + name + "! What would you like to talk about?")
elif mood == "bad" or mood == "not good" or mood == "terrible":
    print("I'm sorry to hear that, " + name + ". I'm here to listen if you want to share.")
else:
    print("I see. Sometimes its hard to put feelings into words.")

hobby = input("Do you have any hobbies or interests you'd like to share? : ").lower()

if hobby:
    print("That's interesting! " + hobby.capitalize() + " sounds like a lot of fun.")
else:
    print("No worries! Sometimes it's nice to just relax and do nothing.")

weather = input("Can I know how's the weather like in your area? : ").lower()

if weather == "sunny":
    print("Sunny days are great for outdoor activities!")
elif weather == "rainy":
    print("Rainy days can be quite cozy")
elif weather == "cloudy":
    print("Cloudy weather can be quite calming.")
else:
    print("Every weather has its own charm!")

question = input("You have any questons related to any city tour or travel? (only name) : ").lower()
if question == "paris":
    print("Paris is known as the City of Light and is famous for its art, fashion, and culture.")
elif question == "new york":
    print("New York City is known as the Big Apple and is famous for its skyline, Broadway shows, and diverse culture.")
elif question == "tokyo":
    print("Tokyo is the capital of Japan and is known for its blend of traditional and modern culture, as well as its technology and cuisine.")
elif question == "sydney":
    print("Sydney is known for its iconic Opera House, beautiful beaches, and vibrant arts scene.")
elif question == "rome":
    print("Rome is known as the Eternal City and is famous for its ancient history, architecture, and art.")
elif question == "london":
    print("London is known for its rich history, iconic landmarks like Big Ben and the Tower of London, and its diverse culture.")
elif question == "dubai":
    print("Dubai is known for its modern architecture, luxury shopping, and vibrant nightlife.")
elif question == "cape town":
    print("Cape Town is known for its stunning landscapes, including Table Mountain and beautiful beaches.")
elif question == "bali":
    print("Bali is known for its beautiful beaches, vibrant culture, and lush landscapes.")
elif question == "hyderabad":
    print("Hyderabad is known for its rich history, delicious cuisine, and iconic landmarks like Charminar and Golconda Fort.")
elif question == "san francisco":
    print("San Francisco is known for the Golden Gate Bridge, Alcatraz Island, and its vibrant tech scene.")
elif question == "singapoere":
    print("Singapore is known for its cleanliness, modern architecture, and diverse culture.")
elif question == "new delhi":
    print("New Delhi is the capital of India and is known for its rich history, vibrant culture, and iconic landmarks like India Gate and Qutub Minar.")
elif question == "vijayawada":
    print("Vijayawada is known for its beautiful temples, scenic landscapes, and vibrant culture.")
elif question == "amsterdam":
    print("Amsterdam is known for its picturesque canals, historic architecture, and vibrant arts scene.")
elif question == "islamabad":
    print("Islamabad is known for its modern architecture, scenic beauty, and vibrant culture.")
elif question == "istanbul":
    print("Istanbul is known for its rich history, stunning architecture, and vibrant culture, bridging Europe and Asia.")  
elif question == "berlin":
    print("Berlin is known for its vibrant arts scene, rich history, and iconic landmarks like the Brandenburg Gate and Berlin Wall.")
elif question == "banglore":
    print("Bangalore is known as the Silicon Valley of India, famous for its tech industry, pleasant climate, and vibrant culture.")
elif question == "darjiling":
    print("Darjeeling is known for its scenic tea gardens, stunning views of the Himalayas, and the historic Darjeeling Himalayan Railway.")
elif question == "hawaii":
    print("Hawaii is known for its beautiful beaches, volcanic landscapes, and rich Polynesian culture.")
else:
    print("I'm sorry, I don't have information on that city right now. or please check the spelling.")

rating = input("On a scale of 1 to 5, how would you rate our conversation today? : ")

if rating in ['1', '2', '3', '4', '5']:
    print("Thank you for your feedback, " + name + "! I appreciate you taking the time to chat with me.")
else:
    print("Nice to chat with you today" , name)
