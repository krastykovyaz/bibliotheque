from fetch import api
T=["Повесть о том, как один мужик двух генералов прокормил","Дикий помещик","Премудрый пискарь","Самоотверженный заяц","Медведь на воеводстве","Орёл-меценат","Карась-идеалист","Коняга","Вяленая вобла"]
for i,t in enumerate(T,1):
    d=api(action="query",prop="revisions",rvprop="content",rvslots="main",titles=f"{t} (Салтыков-Щедрин)",redirects=1)
    for p in d["query"]["pages"].values():
        x=p["revisions"][0]["slots"]["main"]["*"]; print(i,p["title"],len(x)); open(f"raw/{i:02d}.wiki","w").write(x)
