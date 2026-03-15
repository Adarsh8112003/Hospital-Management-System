from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials


def create_calendar_event(user_token,start,end,title):

    creds = Credentials(token=user_token)

    service = build('calendar','v3',credentials=creds)

    event = {
        'summary': title,
        'start': {
            'dateTime': start,
            'timeZone': 'Asia/Kolkata',
        },
        'end': {
            'dateTime': end,
            'timeZone': 'Asia/Kolkata',
        },
    }

    service.events().insert(calendarId='primary', body=event).execute()