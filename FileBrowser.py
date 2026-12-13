#Imports
import os

import streamlit as st

#Inital Setup
if "cwd" not in st.session_state:
    st.session_state["cwd"] = "/"

numColumns = 5


#Display Loop
with st.container(horizontal=True):
    #Control
    # Current Directory Display
    st.text(st.session_state["cwd"])
    # Directory out button
    if st.session_state["cwd"] != "/":
        if st.button("out"):
            #Checking if it is one move from "/"
            if st.session_state["cwd"].count("/") > 1:
                #erase one layer of cwd(current working directory)
                for x in range(len(st.session_state["cwd"])-1, 0, -1):

                    if st.session_state["cwd"][x] == "/":
                        st.session_state["cwd"] = st.session_state["cwd"][:x]
                        st.rerun()
            else:
                #set to /
                st.session_state["cwd"] = "/"
                st.rerun()


#grid setup

grid = st.grid(numColumns)

# get contents of current directory

def listDir(dir):

    return os.listdir(st.session_state["cwd"])


# making dir rerun reset proof

dir = listDir(st.session_state["cwd"])




for file in range(len(dir)):
    #identifying if the contents is a file or folder
    if "." in dir[file][1:-1]:
        with grid.cell():
            with st.container():
                #displaying file icon
                st.image("file-solid.png", caption=dir[file])

    else:
        with grid.cell():
            with st.container():
                #displaying folder icon
                st.image("folder-solid.png", caption=dir[file])
                #displaying enter button
                if st.button(f"Enter {dir[file]}"):
                    #creating new directory after entering
                    if st.session_state["cwd"] == "/":
                        st.session_state["cwd"] = str(st.session_state["cwd"] + str(dir[file]))

                    else:

                        st.session_state["cwd"] = str(st.session_state["cwd"] + "/" + str(dir[file]))
                    st.rerun()
