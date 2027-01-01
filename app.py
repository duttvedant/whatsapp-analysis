import streamlit as st
import preprocess,funcs
import matplotlib.pyplot as plt
import seaborn as sns
st.title("Whatsapp Chat Analyzer")
name=selected_user = st.text_input("Enter your name")
source_list = ["android", "ios", "laptop"]
source = st.selectbox("Source", source_list)
uploaded_file = st.file_uploader("Choose a file")
if uploaded_file is not None:
    # To read file as bytes:
    bytes_data = uploaded_file.getvalue()
    data=bytes_data.decode(encoding='utf-8')
    try:
        df=preprocess.preprocess(data,source)
    except ValueError as e:
        st.error(str(e))
        st.stop()
    df['users'].replace('You', name, inplace=True)
    df.rename(columns={'message_date': 'date'}, inplace=True)
    #df

    #####fetching unique users
    user_list=df['users'].unique().tolist()
    if "group_notif" in user_list:
        user_list.remove("group_notif")
    else:
        pass
    user_list.sort()
    user_list.insert(0,"Overall")
    selection_hogayi_hai= st.selectbox("show analysis wrt",user_list)
    funcs.fetch_stats(selection_hogayi_hai,df)
    user_df,num_messages,words, num_media=funcs.fetch_stats(selection_hogayi_hai,df)
    user_df
    col1,col2,col3=st.columns(3)
    col1.metric("Total Messages", num_messages)
    col2.metric("Total Words", words)
    col3.metric("Total Media", num_media)

    #########monthly timeline
    st.title("Monthly Timeline")
    timeline = funcs.monthly_timeline(selection_hogayi_hai,df)
    fig5,ax5 = plt.subplots()
    ax5.plot(timeline['time'], timeline['message'],color='green')
    plt.xticks(rotation='vertical')
    st.pyplot(fig5)

    #########activity map
    st.title('Activity Map')
    col1,col2 = st.columns(2)

    with col1:
        st.header("Most busy day")
        busy_day = funcs.week_activity_map(selection_hogayi_hai,df)
        fig,ax = plt.subplots()
        ax.bar(busy_day.index,busy_day.values,color='purple')
        plt.xticks(rotation='vertical')
        st.pyplot(fig)

    with col2:
        st.header("Most busy month")
        busy_month = funcs.month_activity_map(selection_hogayi_hai, df)
        fig, ax = plt.subplots()
        ax.bar(busy_month.index, busy_month.values,color='orange')
        plt.xticks(rotation='vertical')
        st.pyplot(fig)

    st.title("Weekly Activity Map")
    user_heatmap = funcs.activity_heatmap(selection_hogayi_hai,df)
    fig,ax = plt.subplots()
    ax = sns.heatmap(user_heatmap)
    st.pyplot(fig)

    #######finding the busiest users in the group(Group level)
    if selected_user == 'Overall':
        st.title('Most Busy Users')
        x,new_df = funcs.most_busy_users(df)
        fig, ax = plt.subplots()

        col1, col2 = st.columns(2)

        with col1:
            ax.bar(x.index, x.values,color='red')
            plt.xticks(rotation='vertical')
            st.pyplot(fig)
        with col2:
            st.dataframe(new_df)

    #######plotting active users
    if selection_hogayi_hai=="Overall":
        st.title("Most Active Users")
        new_df=funcs.active_users(df)
        fig,ax=plt.subplots()               ##BAR GRAPH
        fig2,ax2=plt.subplots()             ##PIE CHART                
           

        st.dataframe(new_df)

        ax.bar(new_df['name'].head(),new_df['percent'].head() )         ##BAR GRAPH
        ax.tick_params(axis='x', rotation=45)
        st.pyplot(fig)
            
        fig2, ax2 = plt.subplots()
        ax2.pie(new_df['percent'], labels=new_df['name'], autopct='%1.1f%%') ##PIE CHART
        st.pyplot(fig2)
    

    st.title("Most Common Words")
    common_df= funcs.common_words(selection_hogayi_hai,df)          
    st.dataframe(common_df)                                                   ####DATAFRAME FOR COMMON WORDS WITH WORDS AND FREQ

    st.title("BARGRAPH")
    fig4,ax4=plt.subplots() 
    ax4.bar(common_df['word'],common_df['frequency'])

    ####plt.ylim(top = max(common_df('frequency')))   FIND HOW TO CUSTOMISE Y-AXIS
    
    ax4.tick_params(axis='x', rotation=45)
    st.pyplot(fig4)                                                           #######BARGRAPH FOR ABOVE DATAFRAME
    
    #########WORDCLOUD
    st.title("WordCloud")
    df_wc=funcs.create_wordcloud(selection_hogayi_hai,df)           
    fig3,ax3=plt.subplots()
    ax3.imshow(df_wc.to_array())
    ax3.axis("off")
    st.pyplot(fig3)                                                            ##########WORDCLOUD 

