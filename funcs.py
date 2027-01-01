import re
import pandas as pd
from wordcloud import WordCloud
from collections import Counter

def get_media(df):
      return df[(df['message'] == "<sticker omitted>\n") |
                    (df['message'] == "<media omitted>\n") |
                    (df['message'] == "<image omitted>\n") |
                    (df['message'] == "<video omitted>\n") |
                    (df['message'] == "<GIF omitted>\n") |
                    (df['message'] == "^<document omitted>\s+.*\.pdf$\n") |
                    (df['message'] == "<voice message omitted>\n"
                     )]
def fetch_stats(selected_user,df):
    if selected_user!="Overall":
        df= df[df['users']==selected_user]
    ########number of messages
    num_messages=df.shape[0]
        
    #######number of words
    words=[]
    for message in df['message']:
        words.extend(message.split())

    #######number of media message
    media=get_media(df)
    num_media = media.shape[0]
    return df,df.shape[0], len(words), num_media


def active_users(df):
    new_df = round((df['users'].value_counts() / df.shape[0]) * 100, 2).reset_index()
    new_df.columns = ['name', 'percent']
    new_df = new_df[new_df['name'] != 'group_notif']
    return new_df

def create_wordcloud(selected_user, df):
    if selected_user!= "Overall":
        df=df[df["users"]==selected_user]
    df = df[df['users'] != 'group_notification']
    df = df.drop(get_media(df).index)
    words = remove_stop_words(df)
    wc=WordCloud(width=500, height=500, min_font_size=10, background_color= 'black')
    df_wc=wc.generate(" ".join(words))
    return df_wc

def common_words(selected_user, df):
    
    file=open('assets\stop_hinglish.txt','r')
    stop_words=file.read()
    if selected_user!="Overall":
        df= df[df['users']==selected_user]
    df = df[df['users'] != 'group_notification']
    df = df.drop(get_media(df).index)
    common_df= pd.DataFrame(Counter(remove_stop_words(df)).most_common(20))
    common_df.columns = ['word', 'frequency']
    return common_df


def remove_stop_words(df):
    file=open('assets\stop_hinglish.txt','r',encoding='utf-8')
    stop_words=set(file.read().lower().split())
    words=[]
    for message in df['message']:
        for word in re.findall(r'\w+', message.lower()):
            if word not in stop_words:
                words.append(word)
    return words

def monthly_timeline(selected_user,df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]
    timeline = df.groupby(['year', 'month_num', 'month']).count()['message'].reset_index()
    time = []
    for i in range(timeline.shape[0]):
        time.append(timeline['month'][i] + "-" + str(timeline['year'][i]))
    timeline['time'] = time
    return timeline


def week_activity_map(selected_user,df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]
    return df['day_name'].value_counts()

def month_activity_map(selected_user,df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]
    return df['month'].value_counts()

def activity_heatmap(selected_user,df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]
    user_heatmap = df.pivot_table(index='day_name', columns='period', values='message', aggfunc='count').fillna(0)
    return user_heatmap


