import streamlit as st
import preprocess,funcs
st.sidebar.title("Whatsapp Chat Analyzer")
uploaded_file = st.file_uploader("Choose a file")
if uploaded_file is not None:
    # To read file as bytes:
    bytes_data = uploaded_file.getvalue()
    data=bytes_data.decode(encoding='utf-8')
    df=preprocess.preprocess(data)
    st.dataframe(df)

    #####fetching unique users
    user_list=df['users'].unique().tolist()
    user_list.remove("group_notification")
    user_list.sort()
    user_list.insert(0,"Overall")
    selection_hogayi_hai= st.sidebar.selectbox("show analysis wrt",user_list)
    funcs.fetch_stats(selection_hogayi_hai)
    if st.sidebar.button("Show"):
        col1,col2,col3,col4,col5=st.beta_columns(4)
        with col1:
            st.header("Total Messages")

