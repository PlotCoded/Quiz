import customtkinter as ctk
import tkinter as tk
from PIL import Image

#Applying the theme of the window
ctk.set_default_color_theme("Gray.json")

class Page(ctk.CTk):
    def __init__(self):
        super().__init__()

        #Adding a title
        self.title("QuizApp")

        #Getting maximum the size of the screen
        self.width = self.winfo_screenwidth() #Getting the user screen width
        self.height = self.winfo_screenheight()  #Getting the user screen height

        #Setting the width and height of the app to max
        self.geometry(f"{self.width}x{self.height}+{-10}+{0}") 

        #Creating grids for widgets placements
        self.columnconfigure(tuple(range(0,21)),weight=1)
        self.rowconfigure(tuple(range(0,21)),weight=1)

        MenuFrame(self)
        TopHorizontalFrame(self)

        self.mainloop()

class QuestionFrame:
    def __init__(self, app):
        self.app = app
    
    def welcome(self):
        #This frame contains the welcome instruction to choose a topic from the Menu Button
        self.question_frame = ctk.CTkFrame(self.app, border_width=1, fg_color="#e3e3e3")
        self.question_frame.grid(row=1, column=0, rowspan=21, columnspan=21,sticky="nsew")

        #Instruction label
        self.instruction_label = ctk.CTkLabel(self.question_frame, text="Please choose a topic listed \n after clicking the Menu button", font=("Comic Sans MS",42), width=200,height=50,fg_color="#e3e3e3")
        self.instruction_label.pack(expand=True, fill="both")

    def about_to_start(self): #Changing the content of the question frame
        #Removing previous widgets
        self.question_frame.grid_forget()

        #Recreating a new question frame for new contents
        self.question_frame = ctk.CTkFrame(self.app, border_width=1, fg_color="#e3e3e3")
        self.question_frame.grid(row=1, column=0, rowspan=21, columnspan=16,sticky="nsew")

        #Instruction Label
        self.instruction_label = ctk.CTkLabel(self.question_frame, text="Please answer the questions listed\n after clicking the button below", font=("Comic Sans MS",48), width=200,height=50,fg_color="#e3e3e3")
        self.instruction_label.pack(expand=True, fill="both")

        #Arrow Image
        self.arrow = ctk.CTkImage(light_image = Image.open("Arrow.jpg"), size=(170,170))

        #arrow label
        self.arrow_label = ctk.CTkLabel(self.question_frame, text="", image=self.arrow)
        self.arrow_label.pack()

        #Start Here Button: This button start the questions for the user to answer
        self.starting_button = ctk.CTkButton(self.question_frame, text="Start Here",width=225,height=105,corner_radius=10, font=("Comic Sans MS",40))
        self.starting_button.pack(expand=True)

#This is the vertical frame placed at the left side of the app
class MenuFrame: 
    def __init__(self, app):
            self.app = app

            self.menu_frame()
            self.scroll_frame()
            self.topic_label()
            self.editor_frame()

    def menu_frame(self):
        #Menu Frame: Contains Scrollable frame
        self.menu_frame = ctk.CTkFrame(self.app, fg_color="#fff", border_width=2)

    def scroll_frame(self):
        #Scrollable frame: Contains Topic label, editor widgets like add, edit, delete and also the topics itself
        self.scroll_frame = ctk.CTkScrollableFrame(self.menu_frame, corner_radius=0, border_width=1, fg_color="#fff",orientation="vertical",)
        self.scroll_frame.pack(expand=True, fill="both")

    def topic_label(self):
        #Topics label
        self.topics_label = ctk.CTkLabel(self.scroll_frame, text="Topics",width=200,height=50,fg_color="#a3a3a3")
        self.topics_label.pack(fill="x",pady=10,padx=10)

    def editor_frame(self):
        #This function is ran when any of the editor buttons are clicked such as search,edit, etc
        def editor_clicked_func(button):
            if button == "Search Button":
                self.search_dialog = ctk.CTkInputDialog(title="Search",text="Please, enter a topic you would like to start")
                print(self.search_dialog.get_input())

            elif button == "Add Button":
                self.add_dialog = ctk.CTkInputDialog(title="Add",text="Please, enter a topic you would like to add")
                print(self.add_dialog.get_input())
                
            elif button == "Edit Button":
                self.edit_dialog = ctk.CTkInputDialog(title="Edit",text="Please, enter a topic you would like to edit")
                print(self.edit_dialog.get_input())

            elif button == "Delete Button":
                self.delete_dialog = ctk.CTkInputDialog(title="Delete",text="Please, enter a topic you would like to delete")
                print(self.delete_dialog.get_input())

        #Editor frame: Contains the search, add, edit, and delete button
        self.editor_frame = ctk.CTkFrame(self.scroll_frame)
        self.editor_frame.pack(fill="x")

        #These are images in the search, add, edit and delete button
        self.search_image = ctk.CTkImage(light_image=Image.open("Search.jpg"),size=(30,30))
        self.add_image = ctk.CTkImage(light_image=Image.open("Add.png"),size=(30,30))
        self.edit_image = ctk.CTkImage(light_image=Image.open("Edit.png"),size=(30,30))
        self.delete_image = ctk.CTkImage(light_image=Image.open("Delete.png"),size=(30,30))

        #These are the editor button. These are kept in the editor frame
        self.search_button = ctk.CTkButton(self.editor_frame,text="",anchor="center",width=30,height=30,border_width=0,image=self.search_image, corner_radius=0,hover_color="#01a9f3")
        self.add_button = ctk.CTkButton(self.editor_frame,text="",anchor="center",width=30,height=30,border_width=0,image=self.add_image, corner_radius=0,hover_color="#01a9f3")
        self.edit_button = ctk.CTkButton(self.editor_frame,text="",anchor="center",width=30,height=30,border_width=0,image=self.edit_image, corner_radius=0,hover_color="#01a9f3")
        self.delete_button = ctk.CTkButton(self.editor_frame,text="",anchor="center",width=30,height=30,border_width=0,image=self.delete_image, corner_radius=0,hover_color="#01a9f3")

        #Displaing the editor buttons(search,add,edit,delete)
        self.search_button.pack(expand=True,fill="x",side="left")
        self.add_button.pack(expand=True,fill="x",side="left")
        self.edit_button.pack(expand=True,fill="x",side="left")
        self.delete_button.pack(expand=True,fill="x",side="left")

        #Running function when buttons are clicked
        self.search_button.bind("<Button-1>",lambda  button: editor_clicked_func("Search Button"))
        self.add_button.bind("<Button-1>",lambda  button: editor_clicked_func("Add Button"))
        self.edit_button.bind("<Button-1>",lambda  button: editor_clicked_func("Edit Button"))
        self.delete_button.bind("<Button-1>",lambda  button: editor_clicked_func("Delete Button"))

        #This variable tells if the instruction page has been displayed or not
        self.about_to_start_present = False

        #This function makes the About to Start page appear and the Welcome page to disappear
        def about_to_start_appear():
            if self.about_to_start_present == False:
                self.Question_frame.question_frame.grid_forget() 
                
                self.Question_frame = QuestionFrame(self.app)
                self.Question_frame.about_to_start()
            else:
                pass

        #These are the subjects of the app acting as number for now
        subjects_list = ["Maths","Chemistry","History","Geography","Biology","Physics","IT","PE","Economics","Sociology","Business","Photography"] 
        
        #Displaying each subject as a button to be clicked in the Scroll Frame
        for x in subjects_list:
            x = ctk.CTkButton(self.scroll_frame, text=x,fg_color="#d3d3de",width=200,height=50,corner_radius=10,border_width=2,hover_color="#b3b3be",command=about_to_start_appear)
            x.pack(expand=True,fill="x",padx=10,pady=10)
        
        #Initializing the QuestionFrame: This would display the "question_frame"
        self.Question_frame = QuestionFrame(self.app)
        self.Question_frame.welcome()

#Note: This class has to be created last because it has to inherit the class MenuFrame and QuestionFrame
#If it wasn't done last, trying the inherit the MenuFrame and Question Frame classes will return-
#undefined classes as an error.
#Top horizontal Frame Widget(contains subject, time, score widgets)
class TopHorizontalFrame(MenuFrame, QuestionFrame):
        def __init__(self, app):
            self.app = app

            self.horizontal_frame()
            self.menu_button()
            self.subject_widget()
            self.time_widget()
            self.score_widget()

            super().__init__(app)
        
        def horizontal_frame(self):
            #Top horizontal Frame(contains subject, time, score labels)
            self.horizontal_frame = ctk.CTkFrame(self.app, fg_color="#c3c3c3", border_width=2)
            self.horizontal_frame.grid(row=0,column=0, columnspan=21, sticky="nsew")

        def menu_button(self):
            #This variable tells if either the Menu Frame is displayed or not
            self.menu_present = False

            #Menu Function: This function makes the menu frame appear and disappear
            def menu_appear():
                if self.menu_present == False: 
                    #Shrinking the question frame when the Menu Button is clicked to make-
                    #space for the Menu frame
                    self.Question_frame.question_frame.grid(column=5,columnspan=16)
                    
                    #Placing the Menu frame
                    self.menu_frame.grid(row=1, column=0, rowspan=21, columnspan=5,sticky="nsew") #Displaying frame
                    self.menu_present = True

                elif self.menu_present == True:
                    #Removing the Menu frame to make space for the Question frame to expand
                    self.menu_frame.grid_forget()

                    #Expanding the Quetion frame
                    self.Question_frame.question_frame.grid(column=0,columnspan=21)
                    self.menu_present = False

            #Menu Button
            self.menu_button = ctk.CTkButton(self.horizontal_frame, text="Menu",width=165,height=85,corner_radius=10,command=menu_appear) 
            self.menu_button.pack(side="left", padx=10)

        def subject_widget(self):
            #subject_label: Note: This label is actually an entry widget. 
            #This is done because a label doesn't have the feature of a corner_radius but an entry does,
            #So using corner_radius makes it look better than just having a staight corner
            self.subject = "PE"
            self.subject_variable = tk.StringVar(value = f"Subject: {self.subject}")
            self.subject_label= ctk.CTkEntry(self.horizontal_frame, textvariable=self.subject_variable, width=250,height=65, corner_radius=100,border_width=3, justify="center",state="disabled")
            self.subject_label.pack(expand=True, side="left")

        def time_widget(self):
            #time_label: Note: This label is actually an entry widget. 
            #This is done because a label doesn't have the feature of a corner_radius but an entry does,
            #So using corner_radius makes it look better than just having a staight corner
            self.time = 0
            self.time_variable = tk.StringVar(value = f"Time: {self.time}mins")
            self.time_label= ctk.CTkEntry(self.horizontal_frame, textvariable=self.time_variable, width=250,height=65, corner_radius=100,border_width=3, justify="center",state="disabled")
            self.time_label.pack(expand=True, side="left")

        def score_widget(self):
            #score_label: Note: This label is actually an entry widget. 
            #This is done because a label doesn't have the feature of a corner_radius but an entry does,
            #So using corner_radius makes it look better than just having a staight corner
            self.marks = 0
            self.score_variable = tk.StringVar(value = f"Score: {self.marks}")
            self.score_label= ctk.CTkEntry(self.horizontal_frame, textvariable=self.score_variable, width=250,height=65, corner_radius=100,border_width=3, justify="center",state="disabled")
            self.score_label.pack(expand=True, side="left")

        def next_button(self):
            #This is an image of an arrow pointing right seen in the button on the top right page
            self.next_image = ctk.CTkImage(light_image = Image.open("Forward.jpg"), size=(30,30))

            #Next Page button
            self.next_button = ctk.CTkButton(self.horizontal_frame, text="", image=self.next_image,width=20,height=20,corner_radius=20,hover_color="#01a9f3")
            self.next_page_button.pack(expand=True, side="left")

Page()

"""Further documentation is described in the Readme files"""