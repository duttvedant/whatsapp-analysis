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
        
        col1,col2,col3=st.columns(3)   

        with col1:
            st.dataframe(new_df)

        with col2:
            ax.bar(new_df['name'].head(),new_df['percent'].head() )
            ax.tick_params(axis='x', rotation=45)
            st.pyplot(fig)
        with col3:
            fig2, ax2 = plt.subplots()
            ax2.pie(new_df['percent'], labels=new_df['name'], autopct='%1.1f%%')
            st.pyplot(fig2)

