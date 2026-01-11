from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# where do you want to work from
job_location_input =  input("Where should the job be: ")
if not job_location_input:
    job_location_input = "Lagos"

#what job are you looking for
job_title_input = input("what job are you looking for: ")
if not job_title_input:
    job_title_input = "Python developer"


def scrape_job(job_title_input = job_title_input, job_location_input = job_location_input):
    # an instance of the driver
    driver = webdriver.Chrome()
    driver.get("https://www.indeed.com")
    time.sleep(3)

    #look for the search bar placeholder and search for the job using the xpath or the css selector

    job_title = driver.find_element(By.ID, "text-input-what")
    job_title.send_keys(job_title_input)
    job_location = driver.find_element(By.ID, "text-input-where")
    job_location.send_keys(job_location_input)

    job_location.send_keys(Keys.RETURN)
    time.sleep(5)

    # to get the jobs specifically
    job_cards = driver.find_elements(By.CSS_SELECTOR, ".job_seen_beacon")
    print(f"Found {len(job_cards)} jobs in this webpage")

    for i in range(min(5, len(job_cards))):
        try:
            title = job_cards[i].find_element(By.CSS_SELECTOR, "h2.jobTitle").text
            company = job_cards[i].find_element(By.CSS_SELECTOR, ".company_location").text
        except:
            print(f"{i+1}. [Could not find details]")

    # to end the whole process
    print("To end the process press enter")
    driver.quit()
scrape_job(job_title_input, job_location_input)






  

    # for i in range(min(10, jobs)):
    #     print(f"{i+1}. {jobs[i].text}")
            

    # input("\n Press Enter to close Browser")
    # driver.quit()