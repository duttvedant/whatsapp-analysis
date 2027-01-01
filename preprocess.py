import re
import pandas as pd

def preprocess(data, source):

    patterns = {
        "android": (
            r'^\d{1,2}/\d{1,2}/\d{2,4},\s*'
            r'\d{1,2}:\d{2}\s?[aApP][mM]\s-\s'
        ),

        "ios": (
            r'^\[\d{1,2}/\d{1,2}/\d{2,4},\s*'
            r'\d{1,2}:\d{2}:\d{2}\s?[aApP][mM]\]\s'
        ),

        "laptop": (
            r'^\[\d{1,2}/\d{1,2}/\d{2,4},\s*'
            r'\d{1,2}:\d{2}:\d{2}\s?[aApP][mM]\]\s'
        )
    }

    pattern = patterns.get(source)

    if pattern is None:
        raise ValueError("Invalid source selected.")
    matches = re.findall(pattern, data, re.MULTILINE)
    if not matches:
        raise ValueError(
            f"Selected source '{source}' does not match the uploaded chat."
        )
    messages = re.split(pattern, data, flags=re.MULTILINE)[1:]
    dates = matches
    df = pd.DataFrame({
        'user_message': messages,
        'message_date': dates
    })
    if source == "android":
        df['message_date'] = pd.to_datetime(
            df['message_date'].str.replace('\u202f', ' ').str.strip(' -'),
            format='%d/%m/%y, %I:%M %p'
        )
    elif source=="laptop":
        df['message_date'] = pd.to_datetime(
            df['message_date'].str.strip('[] '),
            format='%m/%d/%y, %I:%M:%S %p'
        )
    elif source== "ios":
        df['message_date'] = pd.to_datetime(
            df['message_date'].str.replace('\u202f', ' ').str.strip('[] '),
            format='%d/%m/%y, %I:%M:%S %p'
        )



    df.rename(columns={'message_date': 'date'}, inplace=True)

    df.rename(columns={'message_date': 'date'}, inplace=True)
    users=[]
    messages=[]
    for message in df['user_message']:
        entry=re.split('([\w\W]+?):\s', message)
        if entry[1:]:
            users.append(entry[1])
            messages.append(entry[2])
        else:
            users.append("group_notif")
            messages.append(entry[0])
    df['users']=users
    df['message']=messages
    df.drop(columns=['user_message'], inplace=True)
    df['only_date'] = df['date'].dt.date
    df['year']= df['date'].dt.year
    df['month_num'] = df['date'].dt.month
    df['month']=df['date'].dt.strftime('%b')
    df['day']=df['date'].dt.day
    df['day_name'] = df['date'].dt.strftime('%a')
    df['hour']=df['date'].dt.hour
    df['minute']=df['date'].dt.minute
    df.drop(columns=['date'], inplace=True)
    
    period = []
    for hour in df[['day_name', 'hour']]['hour']:
        if hour == 23:
            period.append(str(hour) + "-" + str('00'))
        elif hour == 0:
            period.append(str('00') + "-" + str(hour + 1))
        else:
            period.append(str(hour) + "-" + str(hour + 1))
    df['period'] = period

    return df
