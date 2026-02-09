Daily Motivational Quotes Email
This Python program sends a motivational quote by email every day.
For best results, run it automatically (for example on a server or using a scheduler) so you don’t have to launch it manually each time.
Quotes file
The quotes are stored in:
quotes.txt
Setup
1) Create a .env file
Create a file named .env in the project folder and add the following variables:
USER_SEND=your_email@gmail.com
PASSWORD=your_app_password
RECEIVER1=recipient1@gmail.com
RECEIVER2=recipient2@gmail.com
What these mean:
USER_SEND: the email address used to send the quotes
PASSWORD: your email password (preferably an app password)
RECEIVER1, RECEIVER2, etc.: the recipients who will receive the email

_You are free to modify the script by adding more receivers.
Simply create a dictionary with each recipient’s name and email address (name: address), then loop through it.
Of course you will have to update send_quotes().
