import requests , bs4
url = "https://7107.api.green-api.com/waInstance7107379141/sendMessage/1ffe9e451f9144c38d23b4e04b55f9eba454ce9e9a0e473f82"
headers = {'Content-Type': 'application/json'}
num = "2250500369100"
def main():
    response_art = is_online()
    while response_art[1] != 200:
        response_art = is_online()  
    list_articles = get_list_of_articles(response_art[0])
    list_dict_art = get_list_dict_art(list_articles)
    print(send_text_to_whatsapp(list_dict_art))

def is_online():
    return (requests.get("https://www.developpez.com/"),requests.get("https://www.developpez.com/").status_code)
    


def get_list_of_articles(response):
    return bs4.BeautifulSoup(response.content,"html.parser").find("div",class_="colonneActu").find_all("article")[:5]


def get_list_dict_art(list_articles):
    list_dict_art = []
    for art in list_articles:
        d = {
            "des_art":art.find("a").get_text(strip=True) + art.find("span").get_text(strip=True),
            "link_art":art.find("a")["href"],
            "hour_art":art.find("div").find("time")["datetime"].replace("T","--")                
        }
        list_dict_art.append(d)
    return list_dict_art

def send_text_to_whatsapp(list_dict):
    for dict_art in list_dict:
        s = dict_art["des_art"] + "\n" + dict_art["hour_art"] + "\n" + dict_art["link_art"]
        payload = {
            "chatId": f"{num}@c.us", 
            "message": f"{s}", 
            "linkPreview": "true", 
            "typePreview": "small",  
            }
        r = requests.post(url, json=payload, headers=headers)
    return r.text.encode("utf8")

if __name__ == "__main__":
    main()
