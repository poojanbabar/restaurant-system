
import streamlit as st
from config import db, cursor
import bcrypt
from datetime import date

st.title("🍽️ Restaurant & Hotel Booking System")
if "user_id" not in st.session_state:
    st.session_state.user_id = None
def register():

    st.subheader("Register")

    name = st.text_input("Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    phone = st.text_input("Phone")

    if st.button("Register"):

        hashed_pw = bcrypt.hashpw(
            password.encode(),
            bcrypt.gensalt()
        )

        cursor.execute("""
        INSERT INTO users(name,email,password,phone)
        VALUES(%s,%s,%s,%s)
        """,(name,email,hashed_pw,phone))

        db.commit()

        st.success("Registered Successfully")
def login():

    st.subheader("Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        cursor.execute(
            "SELECT * FROM users WHERE email=%s",
            (email,)
        )

        user = cursor.fetchone()

        if user and bcrypt.checkpw(
            password.encode(),
            user['password']
        ):
            st.session_state.user_id = user['user_id']
            st.success("Login Successful")
        else:
            st.error("Invalid Login")
def logout():
    st.session_state.user_id = None            
if st.session_state.user_id is None:

    menu = st.sidebar.selectbox(
        "Menu",
        ["Login","Register"]
    )

    if menu == "Login":
        login()
    else:
        register()

else:

    menu = st.sidebar.selectbox(
        "Dashboard",
        ["Table Booking",
         "Room Booking",
         "Review",
         "Logout"]
    )
user_id = st.session_state.user_id
if menu == "Table Booking":

    st.header("Table Booking")

    booking_date = st.date_input("Date")
    meal = st.selectbox(
        "Meal",
        ["Breakfast","Lunch","Dinner"]
    )

    persons = st.number_input("Persons",1)

    if st.button("Book"):

        cursor.execute("""
        SELECT * FROM restaurant_tables
        WHERE capacity >= %s LIMIT 1
        """,(persons,))

        table = cursor.fetchone()

        if table:

            cursor.execute("""
            INSERT INTO table_booking
            (user_id,table_id,
            booking_date,meal_type,
            persons,status)
            VALUES(%s,%s,%s,%s,%s,'Booked')
            """,(st.session_state.user_id,
                 table['table_id'],
                 booking_date,
                 meal,
                 persons))

            db.commit()

            st.success("Table Booked")