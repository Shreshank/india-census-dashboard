import numpy as np
import pandas as pd
import streamlit as st
import plotly.graph_objs as go
import plotly.express as px

st.set_page_config(
    layout="wide",
    page_title="India Census Data Analytics",
    page_icon="📈"
)

df = pd.read_csv('india_m.csv')
df['District'] = df['District'].str.title()

list_of_states = df['State'].unique().tolist()
list_of_states.insert(0, 'Overall India')

primary_list = df.columns[5:].tolist()

st.sidebar.title('India Census Analysis 2011')
state = st.sidebar.selectbox('Select State', list_of_states)
primary = st.sidebar.selectbox('Select Primary Parameter', primary_list)
secondary = st.sidebar.selectbox('Select Secondary Parameter', primary_list)
style = st.sidebar.selectbox('Select Style Parameter', ["basic", "carto-darkmatter", "carto-darkmatter-nolabels",
                                                        "carto-positron", "carto-positron-nolabels", "carto-voyager", "carto-voyager-nolabels", "dark",
                                                        "light", "open-street-map", "outdoors", "satellite", "satellite-streets", "streets"])
plot = st.sidebar.button('Plot')

if plot:
    st.text('size represents primary data')
    st.text('color represents secondary data')
    if state == 'Overall India':
        fig = px.scatter_map(df, lat='Latitude', lon='Longitude', zoom=4,
                                size=primary, color=secondary, map_style=style,
                                color_continuous_scale=px.colors.cyclical.Edge_r, size_max=30,
                                width=1000, height=650, hover_name='District')
        st.plotly_chart(fig)
    else:
        state_df = df[df['State'] == state]
        fig = px.scatter_map(state_df, lat='Latitude', lon='Longitude', zoom=6,
                             size=primary, color=secondary, map_style=style,
                             color_continuous_scale=px.colors.cyclical.Edge_r, size_max=30,
                             width=1000, height=700, hover_name='District')
        st.plotly_chart(fig)