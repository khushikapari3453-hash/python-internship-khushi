budget=int(input("enter your budget:"))
city=input("enter your city:")
service=input("enter service:")

score=0

if(budget>=50000):
    score=score+40

if(city.lower() in ("rajkot","surat", "ahmedabad")):
     score=score+30

if(service.lower() in ("SEO","APP")):
     score=score+30

if(score>=70):
     print("lead category:hot")

elif(score>=40):
     print("lead category:warm")

else:
     print("lead category:cold")