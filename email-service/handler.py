import json
import smtplib

def send_email(event, context):

    body = json.loads(event["body"])

    email = body["email"]
    type = body["type"]

    subject = ""
    message = ""

    if type == "SIGNUP_WELCOME":
        subject = "Welcome to HMS"
        message = "Thank you for signing up"

    if type == "BOOKING_CONFIRMATION":
        subject = "Appointment Confirmed"
        message = "Your appointment is confirmed"

    server = smtplib.SMTP("smtp.gmail.com",587)
    server.starttls()

    server.login("yourgmail@gmail.com","app_password")

    msg = f"Subject:{subject}\n\n{message}"

    server.sendmail("yourgmail@gmail.com",email,msg)

    server.quit()

    return {
        "statusCode":200,
        "body":json.dumps({"message":"email sent"})
    }