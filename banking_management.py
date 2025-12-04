'''
DATABASE
'''

import sqlite3 as sq
conn=sq.connect('project.db')
cursor=conn.cursor()

# table='''
# create table customer
# (
# cid integer primary key AutoIncrement,
# cname text not null,
# password text not null,
# pin integer not null,
# balance integer not null
# )
# '''
# cursor.execute(table)


# query="insert into customer (cname,password,pin,balance) values ('vibin','Vibin@123',6379,4000)"
# cursor.execute(query)
# conn.commit()


import streamlit as st
menu=['signup','login']
option=st.selectbox('choose the option',menu)


if 'logged' not in st.session_state:
    st.session_state.logged=False
    st.session_state.user=''


def password_validation(password):
    u_count=0
    l_count=0
    n_count=0
    s_count=0
    for i in password:
        if i.isupper():
            u_count+=1
        elif i.islower():
            l_count+=1
        elif i.isdigit():
            n_count+=1
        else:
            s_count+=1
    if len(password)>=8 and u_count>0 and l_count>0 and n_count>0 and s_count>0:
        return True
    else:
        return False


def user_validation(name):
    query="select cname from customer"
    cursor.execute(query)
    data=cursor.fetchall()
    for i in data:
        if name==i[0]:
            return False
    else:
        return True



def signup():
    name=st.text_input('enter your name')
    password=st.text_input('enter your password')
    c_pass=st.text_input('re-enter your password')
    pin=st.number_input('enter your pin',min_value=1000,max_value=9999)
    c_pin = st.number_input('re-enter your pin', min_value=1000, max_value=9999)
    amount=st.number_input('enter the amount you want to deposit',min_value=500)
    submit=st.button('CREATE',type="primary")
    if submit:
        if password==c_pass and pin==c_pin:
            p=password_validation(password)
            u=user_validation(name)
            if u:
                if p:
                    query="insert into customer (cname,password,pin,balance) values(?,?,?,?)"
                    cursor.execute(query,(name,password,pin,amount))
                    conn.commit()
                    st.success('ACCOUNT CREATED SUCCESSFULLY')
                    st.balloons()
                else:
                    st.warning('password is not strong')
            else:
                st.warning('username already exist')
        else:
            st.warning('password or pin is mismatching')


def login():
    u_name=st.text_input('enter your name')
    password=st.text_input('enter your password')
    login=st.button('login',type='primary')
    if login:
        query="select password from customer where cname=?"
        cursor.execute(query,(u_name,))
        data=cursor.fetchall()[0][0]
        if data==password:
            st.session_state.logged=True
            st.session_state.user=u_name
        else:
            st.warning('login failed')



if option=='signup':
    signup()
else:
    login()


def deposit(u_name):
    pin=st.number_input('enter your pin',min_value=0)
    amount=st.number_input('enter your amount',min_value=0)
    deposit=st.button('deposit',type='primary')
    if deposit:
        query="select pin from customer where cname=?"
        cursor.execute(query,(u_name,))
        data_pin=cursor.fetchall()[0][0]
        if pin==data_pin:
            sql="update customer set balance=balance+ ? where cname= ?"
            cursor.execute(sql,(amount,u_name))
            conn.commit()


def withdraw(u_name):
    pass


if st.session_state.logged:
    option=['deposit','withdraw','balance check']
    choose=st.radio('choose the operation',option)
    if choose=='deposit':
        deposit(st.session_state.user)
    elif choose=='withdraw':
        withdraw(st.session_state.user)













