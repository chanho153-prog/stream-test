import streamlit as st
import time
import numpy as np
import pandas as pd

info = '버튼을 누르셨네요. 아직 이 홈페이지는 제작중입니다.'

def generation():
    for ch in info :
        yield ch
        time.sleep(0.05)

placeholder = st.empty()

if 'clicked' not in st.session_state :
    st.session_state.clicked = False 

if not st.session_state.clicked :
    with placeholder :
        if st.button("button", disabled=True) :
            st.session_state.clicked = True 
            st.write_stream(generation)

else :
    with placeholder :
        st.write(info)