#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import streamlit as st
import plotly.express as px


# In[2]:


merged_df = pd.read_csv("merged11.csv")
merged_df = merged_df.dropna(subset=["price", "pop_score"])


# In[3]:


st.title("大阪居酒屋検索アプリ")
price_limit = st.slider(
    "1人予算上限（円）",
    min_value=2000,max_value=10000,step=300,value=6000
    )
score_limit = st.slider(
    "人気スコア下限",
    min_value=0.0,max_value=30.0,step=1.0,value=5.0
    )


# In[4]:


filtered_df = merged_df[
    (merged_df["price"] <= price_limit) &
    (merged_df["pop_score"] >= score_limit)
]


# In[5]:


fig = px.scatter(
    filtered_df,
    x="pop_score",
    y="price",
    hover_data=["name_salon", "access", "star", "review"],
    title="居酒屋 人気スコアと予算の分布"
)
st.plotly_chart(fig)


# In[6]:


selected_shop = st.selectbox(
    "気になる居酒屋を選んで詳細を確認",
    filtered_df["name_salon"]
)
if selected_shop:
    shop_url = filtered_df[filtered_df["name_salon"] == selected_shop]["link_detail"].values[0]
    st.markdown(f"[{selected_shop} 食べログ詳細ページへ]({shop_url})", unsafe_allow_html=True)


# In[7]:


sort_key = st.selectbox(
    "ランキングの並び替え基準を選択",
    ("star", "pop_score", "review", "price")
)
ascending = True if sort_key == "price" else False


# In[8]:


st.subheader(f"{sort_key}順 居酒屋上位10店舗")
ranking_df = filtered_df.sort_values(by=sort_key, ascending=ascending).head(10)
st.dataframe(ranking_df[
    ["name_salon", "access", "price", "star", "review", "pop_score"]
])


# In[ ]:




