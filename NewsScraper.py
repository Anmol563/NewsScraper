# use news api

import requests

# api_key = aed46c00e6aa40edb6a78fd25ed22241

url_tech = f"https://newsapi.org/v2/top-headlines?category=technology&apiKey=aed46c00e6aa40edb6a78fd25ed22241"
url_sports = f"https://newsapi.org/v2/top-headlines?category=sports&apiKey=aed46c00e6aa40edb6a78fd25ed22241"


options = input("select 1 for tech news 2 for sports news:")


if options == "1":
    print("Top Tech Headlines:")
    response = requests.get(url_tech)
    if response.status_code == 200:
        data = response.json()
        articles = data["articles"]
        no = 1
        for article in articles[:5]:
            print(f"{no}. {article["title"]} ")
            no = no + 1

    while True:
        choice = input(
            "\nEnter article number for details (or 'b' to go back): ")
        if choice.lower() == 'b':
            break

        try:
            user_choice = int(choice) - 1
            if 0 <= user_choice < len(articles):
                selected_article = articles[user_choice]
                dis = selected_article.get("desciption")
                print(f"Description: {dis}")

        except ValueError:
            print("Invalid input. Please enter a number or 'b'.")

    else:
        print("error")
        site_error = response.json()
        print(site_error)

elif options == "2":
    print("Top Sports Headlines:")
    response = requests.get(url_sports)
    if response.status_code == 200:
        data = response.json()
        articles = data["articles"]
        no = 1
        for article in articles[:5]:
            print(f"{no}. {article["title"]} ")
            no = no + 1

    else:
        print("error")
        site_error = response.json()
        print(site_error)
try:
    pass
except requests.exceptions.ConnectionError as e:
    print("Connection Error:", e)
except requests.exceptions.RequestException as f:
    print("Request Error:", f)
    print("Request Error:", f)
