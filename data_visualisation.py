import requests
import matplotlib.pyplot as plt

url = "https://my.api.mockaroo.com/marks.json?key=58a7f120"
response = requests.get(url)
students = response.json()   

names = [s["name"] for s in students]
avg_hindi = sum(s["hindi"] for s in students) / len(students)
avg_english = sum(s["english"] for s in students) / len(students)
avg_maths = sum(s["maths"] for s in students) / len(students)

subjects = ["Hindi", "English", "Maths"]
averages = [avg_hindi, avg_english, avg_maths]

plt.bar(subjects, averages)
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.title("Average Marks by Subject")
plt.ylim(0, 100)
plt.show()
