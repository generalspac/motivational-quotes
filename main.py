import smtplib
import datetime as dt
import random
import os
from dotenv import load_dotenv



load_dotenv()

def send_quotes(**kwargs):
    user=os.getenv('USER_SEND')
    password=os.getenv('PASSWORD')
    connection=smtplib.SMTP("smtp.gmail.com")
    connection.starttls()
    connection.login(user=user,password=password)
    connection.sendmail(from_addr=user, to_addrs=os.getenv('RECEIVER1'),msg=f'subject:motivation\n\n{kwargs["msg"]}')

    connection.sendmail(from_addr=user,to_addrs=os.getenv("RECEIVER2"),msg=f'subject:motivation\n\n{kwargs["msg"]}')
    connection.close()


day=dt.datetime.now()
l=[0,1,2,3,4]
if day.weekday() in l:
    with open("quotes.txt") as file:
        quote_liste=file.readlines()
        day_quote=random.choice(quote_liste)
        send_quotes(msg=day_quote)


