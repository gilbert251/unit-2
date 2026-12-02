import json

with open("anime.json", "r", encoding="utf-8") as f:
    data = json.load(f)

anime_list = data["data"]   # a list of 25 anime (each one is a dictionary)
#note that what except keyerror does is just ignoring any values that would give errors otherwise


# ------------------------------------------------------------
# Q1. Filtering and counting
# Print the title and score of every anime with a score
# greater than 9.0. Then print how many there were.
# ------------------------------------------------------------
def scores(anime_list):
    print("all anime with a scores of 9+")
    high_score_amount=0
    for i in anime_list:
        try:
            if i["score"]>=9:
                print(i["title"])
                high_score_amount+=1

        except KeyError:
            continue

    print(f"total anime rated 9 or higher:{high_score_amount}")
scores(anime_list)





# ------------------------------------------------------------
# Q2. Accumulator
# Calculate and print the average score of all the anime
# in the list. Round the answer to 2 decimal places.
# ------------------------------------------------------------

def average_score(anime_list):
    list=0
    count=0
    for i in anime_list:
        try:
            score = i["score"]
            list+=score
            count+=1
        except KeyError:
            continue
    print (f"average score of all anime:{list/count:.2f}")
average_score(anime_list)




# ------------------------------------------------------------
# Q3. Finding the maximum
# Print the title and episode count of the anime that has the
# most episodes.
# Hint: look closely at the "episodes" values. Does every
# anime have a number?
# ------------------------------------------------------------
def highest_episodes(anime_list):
    episode_record=0
    episodes=0
    
    for i in anime_list:
        if type(i["episodes"]) != int:
            continue
        else:
            episodes=i["episodes"]
            if episodes > episode_record:
                episode_record=episodes
                title = i["title_english"]
    print(f"anime with the most episodes is:{title} with {episode_record} episodes")
highest_episodes(anime_list)
# ------------------------------------------------------------
# Q4. Nested lists
# Each anime has a "genres" list. Each item in that list is a
# dictionary with a "name" key (for example, "Comedy").
# Print the title of every anime that has the genre "Comedy".
# ------------------------------------------------------------

def generes(anime_list):
    user_input = input("Enter the genre you want to search for(for example, comedy) and make sure you spell it properly: ").capitalize()
    print(f"all anime with the genre {user_input}")
    for i in anime_list:
        try:
            for j in i["genres"]:
                if j["name"]==user_input:
                    print(i["title"])
        except KeyError:
            continue
generes(anime_list)
