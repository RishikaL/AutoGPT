import yagmail

# Sender and receiver (you can send to yourself for testing)
sender_email = "lakshminarayanarishika01@gmail.com"
receiver_email = "rishika2478@gmail.com"

# Ask for app password securely (you won't type it in the script)
app_password = input("yfcl xote ggrz proe")

# Email subject and body
subject = "🎉 Exciting Birthday Party Invitation! 🎉"

body = """
Hello there! 🎈

Get ready for some fun because the birthday party details are here:

1. The birthday party will be starting at 8 pm on Friday.
2. Many funny activities at the party.
3. The party will end at 12 pm in James’ home.

Don't miss out on the fun! 🥳

Cheers,
Rishika L.
"""

def send_mail():
    try:
        yag = yagmail.SMTP(sender_email, app_password)
        yag.send(to=receiver_email, subject=subject, contents=body)
        print("Email sent successfully! 🚀")
    except Exception as e:
        print("Oops! Something went wrong:", e)

if __name__ == "__main__":
    send_mail()
