#### Video
https://github.com/Iamabot12354/Streamlit-File-Browser/blob/main/2026-12-12%2022-53-35.mp4

#### Project Description
This project was created as a very simple light file browser for linux and may run on macOS not sure, it can browse through the file system and starts at / on start. It identifies the difference between folders and files and identifies this through different icons depending on which one it is

#### Features
- Displaying contents of directories and identifying if it is a folder or  a file
- Entering different directories
- Displaying current directory
- An out button that allows the user to exit one layer of the directory, ie. /home/Desktop to /homefile

#### Installation instructions
- Run on linux for guaranteed compatibility, but MacOS may work as well 
- On the python install, install streamlit 
- Have the python file in the same directory as the images

#### How to run the application
- In the folder with the python file in it run `streamlit run FileBrowser.py`
- It will probably launch a window with your default browser to the page but if not visit localhost:8501
- Use the buttons to navigate around the system
- This application is not very robust so if it crashes reload the web page and it should reset

#### Lessons learned
- While creating this application I prior to this tried to make a usb iso flasher similar to balena etcher, but ended up with a small error in the code that tried to reflash my system drive resulting in the loss of my data on that drive and needing to reinstall the operating system, this has lead me to learn to be extra careful around editing files and to potentially run it in a virtual machine if needed to prevent this
- Documentation along with the forum or stack overflow posts are a great source of information to fix errors or find solutions with

#### Opportunities
- Extend the features of the browser to make it crash proof
- More actions like creating and deleting files
- Customization options for the way it looks

#### Wins
- I am most proud of achieving this whole project in a couple of hours due to the system wipe to my system being earlier around 5PM and not starting to work on it until around 8PM 

#### Sources
- No AI was used to create this application
- Images are from fontawesome.com
- Used Python documentation
- Used streamlit documentation
- Used discuss.streamlit.io/t/session-state-variables-are-re-initialized-to-initial-state-going-through-pages/19129/6
