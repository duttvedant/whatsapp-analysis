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
    num_media = df[(df['message'] == "<sticker omitted>\n") |
                (df['message'] == "<image omitted>\n") |
                (df['message'] == "<video omitted>\n")].shape[0]
    return df,df.shape[0], len(words), num_media


def active_users(df):
    new_df = round((df['users'].value_counts() / df.shape[0]) * 100, 2).reset_index()
    new_df.columns = ['name', 'percent']
    new_df = new_df[new_df['name'] != 'group_notif']
    return new_df