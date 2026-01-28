# -*- coding: utf-8 -*-
"""
Created on Wed Jan 28 10:41:32 2026

@author: jelme
"""

import streamlit as st


st.set_page_config(page_title = 'Number of minutes studied')

st.title('Number of minutes')

st.write('Number of minutes studied today')

if 'minutes' not in st.session_state:
    st.session_state.minutes = 0
    
col1, col2, col3 = st.columns(3)

with col1:
    if st.button('+5 minutes'):
        st.session_state.minutes += 5

with col2:
    if st.button('+25 minutes'):
        st.session_state.minutes += 25
        
with col3:
    if st.button('reset'):
        st.session_state.minutes = 0


st.write(f'You have studied for **{st.session_state.minutes}** minutes today')

goal = st.slider('What is your goal?', 1, 540, value = 120)

studied_pom = st.session_state.minutes / 25

npom = round(goal / 25, 1)

st.write(f"This is **{npom}** pomodoro's")

progress = min(st.session_state.minutes / goal, 1)
st.progress(progress)


if st.session_state.minutes < 0.40*goal:
    st.error('🔴 Too little studied')
elif st.session_state.minutes < goal:
    st.warning("🟡 Going strong, getting there")
else:
    st.success('🟢 Minutes goal is achieved')
    

st.write(f"You have studied {studied_pom} Pomodoro's")