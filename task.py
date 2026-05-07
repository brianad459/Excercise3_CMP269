import requests
import json
import os

from requests import HTTPError


def task_1_append_logger():

    print("--- Task 1: Append Logger ---")


#This creates a file

    textarea = "session_log.txt"
    with open(textarea, 'a') as s:
        print("Write something here: ")
        s.write(input() + "\n")

#This uses the same file and reads the body, from the input given from the user
    with open(textarea, 'r') as s:
        print("Log History")
        print(s.read())

def task_2_word_count_utility():

    print("--- Task 2: The File Analyzer ---")

    textarea2 = "session_log.txt"
    with open(textarea2, 'w') as s:
        print("Write something here: ")
        text = ( "Knowledge is Power. Go Lightning! Python makes data easy.")
        s.write(text)

    words = text.split()
    lengthS = len(words)

    print("Number of words:", lengthS)

    for w in words:
        print(w)



def task_3_api_status_checker():

    print("--- Task : api_status_checker ---")


    url = "https://jsonplaceholder.typicode.com/posts/101"

    try:
        response = requests.get(url)
        state = response.status_code
        if state == 200:
            data = response.json()
            print(data)
        if state == 404:
            print("Error: Post not found.")


    except (PermissionError, HTTPError):
        print("You don't have permission")


def task_4_data_filtering():

    print("--- Task 4: JSON Data Processing")

    url = "https://jsonplaceholder.typicode.com/users"

    response = requests.get(url)
    data =  response.json()

    #Look inside this user item,
    # go to its address, then go to suite. If the suite value is not empty,
    # run the code inside the if.

    for item in data:
        if item["address"]["suite"]:
            print("Name:", item["name"])


def task_5_integration_report():

    print("--- Task 5: The Integration Challenge ---")

    url = "https://jsonplaceholder.typicode.com/posts/1"

    response = requests.get(url)
    data = response.json()

    title = data["title"]
    body = data["body"]

    with open("api_report.txt", "w") as report:
        report.write("API Report\n")
        report.write("----------\n")
        report.write("Title: " + title + "\n\n")
        report.write("Body:\n")
        report.write(body + "\n")

    print("Report Generated")


if __name__ == "__main__":
    # You can uncomment these as you complete them to test your code
    task_1_append_logger()
    task_2_word_count_utility()
    task_3_api_status_checker()
    task_4_data_filtering()
    task_5_integration_report()
    pass
