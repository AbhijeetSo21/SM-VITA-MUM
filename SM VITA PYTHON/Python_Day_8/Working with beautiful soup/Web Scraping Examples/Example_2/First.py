import requests
from bs4 import BeautifulSoup

# Fetch the page content
url = "https://www.rediff.com/cricket/report/asia-cup-india-vs-naqvi-trophy-tussle-drags-on/20251001.htm"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# Extract the first paragraph

paragraph = soup.find("p",class_="rbig").text.   # rbig is checked from inspect method then only we can give class name as rbig 

# Print the result
print("First Paragraph:", paragraph)

response=requests.get("https://www.geeksforgeeks.org/machine-learning/machine-learning/")
soup = BeautifulSoup(response.text, "html.parser")

# Extract the first paragraph

paragraph = soup.find("p").text

# Print the result
print("First Paragraph:", paragraph)
