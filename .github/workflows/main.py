##################### Extra Hard Starting Project ######################
import random
import os

# 1. Update the birthdays.csv
import pandas as pd
import datetime as dt
import smtplib
from pathlib import Path



my_email = "saruyogathrisha@gmail.com"
#to_email = "thrisha388@gmail.com"
password = MY_APP_PASSWORD

bdayfile = pd.read_csv('birthdays.csv')

def send_a_wish(to_mail, wish):

    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(my_email, password)
        connection.sendmail(from_addr=my_email,
                            to_addrs=to_mail,
                            msg=f"Subject:Biggg Dayyy!!!\n\n{wish}\n"
                            )



# 2. Check if today matches a birthday in the birthdays.csv

current_date = dt.datetime.now()
current_month = current_date.month
current_day = current_date.day


# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv
folder = Path(r"C:\Users\saru.yoga.thrisha.a\PycharmProjects\automated birthday wisher extra hard\letter_templates")
files = [f for f in folder.iterdir() if f.is_file()]

# 4. Send the letter generated in step 3 to that person's email address.


for _, row in bdayfile.iterrows():
  if row['month'] == current_month and row['day'] == current_day:
        bday_girlorboy = row['name']
        bday_mail = row['email']

        random_file = random.choice(files)
        with open(random_file, 'r') as f:
            random_wish = f.read()
            updated_wish = random_wish.replace("[NAME]", bday_girlorboy )
            print(updated_wish)

        send_a_wish(bday_mail, updated_wish)

