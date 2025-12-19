import streamlit as st
import pandas as pd
from supabase import create_client

#------------------------------------
#supabase configuration
#-----------------------------------
SUPABASE_URL="https://pginvlmvbfjmfakcrxnd.supabase.co"
SUPABASE_KEY="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InBnaW52bG12YmZqbWZha2NyeG5kIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjYwNDIxMDcsImV4cCI6MjA4MTYxODEwN30.HAkIdxb694ZLJ9R9O1QLTCpmix7GcDjiGZZDt4-Heak"
supabase=create_client(SUPABASE_URL, SUPABASE_KEY)

#---------------------------------
#Streamlit UI
#---------------------------------
st.title("HDFC BANK (supabase)")
###########################################
menu =["REGISTER","VIEW"]
choice =st.sidebar.selectbox("Menu",menu)

#----------------------------------
# REGISTER
#------------------------------if choice=="REGISTER":

name=st.text_input("Enter name")
age=st.number_input("AGE",min_value=18)
account=int(st.number_input("ACCOUNT NUMBER"))
bal=st.number_input("BALANCE",min_value=500)
if st.button("Save"):
        supabase.table("users2").insert({
            "name":name,
            "age":age,
            "account":account,
            "balance":bal}).execute()
        st.success("users added successfully")
# ------------------------------------
# VIEW
# ------------------------------------
if choice == "VIEW":
    st.subheader("View Users")
    data = supabase.table("users2").select("*").execute()
    df = pd.DataFrame(data.data)
    st.dataframe(df)



                                                                
