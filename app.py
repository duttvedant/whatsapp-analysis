import streamlit as st
import preprocess,funcs
import matplotlib.pyplot as plt
st.title("Whatsapp Chat Analyzer")
name=selected_user = st.text_input("Enter your name")
uploaded_file = st.file_uploader("Choose a file")
if uploaded_file is not None:
    # To read file as bytes:
    bytes_data = uploaded_file.getvalue()
    data=bytes_data.decode(encoding='utf-8')
    df=preprocess.preprocess(data)
    df['users'].replace('You', name, inplace=True)
    #df

    #####fetching unique users
    user_list=df['users'].unique().tolist()
    user_list.remove("group_notif")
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

