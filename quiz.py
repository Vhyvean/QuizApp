import tkinter as tk   #Importing tkinter for GUI creation
from tkinter import messagebox  #Import messagebox for popup messages
import json, random  #Import json for loading questions and random for shuffling

with open('questions.json', 'r') as file: #Load questions from JSON file
    questions = json.load(file)  #Store the JSON data as a Python list of dictionaries
    
    class QuizApp:  #Define the main Quiz Application class
        def __init__(self, master):  #Initialize the application
            self.master = master #Set the main window
            self.master.title("General Knowledge Quiz") #Set window title
            self.master.geometry("500x400")  #Set window size
            self.master.config(bg="light gray")  #Set background color
            
            #Initialize quiz variables
            self.current_question = 0  #Index of the current question
            self.score = 0   #Track the user's score
            self.selected_option = tk.StringVar()  #Store the selected answer in a StringVar
            self.timer_seconds = 15  #Set time limit per question
            self.timer_label = None  #Label to display timer
            self.timer_job = None  #Store the ID for the timer job
            
            #Shuffle questions for randomness
            random.shuffle(questions)  #Shuffle the list of questions
            
            #Show the start screen first
            self.show_start_screen()  #Display the start screen
            
        # -------START SCREEN-------
        def show_start_screen(self): #Display the start screen
            self.clear_screen()  #Clear any existing widgets
            
            #Title label
            tk.Label(self.master, text="Welcome To The Quiz App!", font=("Arial", 18, "bold"), bg="light gray", fg="black").pack(pady=50) 
            
            #Start button
            tk.Button(self.master, text="Start Quiz", font=("Arial", 12, "bold"), bg="blue", fg="white", command=self.start_quiz).pack(pady=10)
            
        # -------START QUIZ-------
        def start_quiz(self): #Start the quiz
            self.current_question = 0  #Reset current question index
            self.score = 0    #Reset score
            self.display_question()  #Display the first question
            
        # -------DISPLAY QUESTION-------
        def display_question(self): #Display the current question
            self.clear_screen()   #Clear existing widgets
            question = questions[self.current_question] #Get the current question
            self.selected_option.set(None)  #Reset selected option
            
            #Question label
            tk.Label(self.master, text=f"Q{self.current_question + 1}: {question['question']}", wraplength=400, justify="left", font=("Arial", 13), bg="light gray").pack(pady=20)
            
            #Options buttons (radio buttons)
            for option in question['options']:
                tk.Radiobutton(self.master, text=option, variable=self.selected_option, value=option, font=("Arial", 11), bg="light gray").pack(anchor="w", padx=50)
                
            #Timer label
            self.timer_label = tk.Label(self.master, text=f"Time Left: {self.timer_seconds}seconds", font=("Arial", 10), bg="light gray", fg="red")
            self.timer_label.pack(pady=10)
            
            #Next button
            tk.Button(self.master, text="Next", font=("Arial", 12, "bold"), bg="green", fg="white", command=self.next_question).pack(pady=20)
            
            #Start countdown timer
            self.start_timer()
            
        # -------TIMER FUNCTIONALITY-------
        def start_timer(self): #Start the countdown timer
            self.time_left = self.timer_seconds #Set time left to the initial timer seconds
            self.update_timer() #Update the timer display
            
        def update_timer(self):  #Update the timer every second
            self.timer_label.config(text=f"Time left: {self.time_left}seconds") #Update timer label
            if self.time_left > 0:  #If time is left
                self.time_left -= 1 #Decrease time left
                self.timer_job = self.master.after(1000, self.update_timer) #Call this function again after 1 second
            else: #If time is up
                messagebox.showinfo("Time Up!", "You ran out of time!") #Show time up message
                self.next_question()  #Move to the next question
                
        def stop_timer(self):  #Stop the countdown timer
            if self.timer_job: #If a timer job is running
                self.master.after_cancel(self.timer_job)  #Cancel the scheduled timer job
                self.timer_job = None  #Reset the timer job ID
                
        # -------NEXT QUESTION-------
        def next_question(self): #Handle moving to the next question
            self.stop_timer()  #Stop the timer
            answer = self.selected_option.get()  #Get user's selected answer
            
            #Warn if no option selected
            if answer == "None":  #If no option is selected
                messagebox.showwarning("Warning", "Please select an option!")  #Show warning message
                self.start_timer()  #Restart the timer
                return  #Exit the function early
            
            #Check if the answer is correct
            if answer == questions[self.current_question]['answer']:  #If the answer is correct
                self.score += 1  #Increase score
                
            #Move to the next question or end quiz
            self.current_question += 1 #Increase current question index
            if self.current_question < len(questions): #If there are more questions
                self.display_question() #Display the next question
            else: #If quiz is over
                self.show_result()  #Show the result screen
            
        # -------SHOW RESULT-------
        def show_result(self): #Display the final score
            self.clear_screen()  #Clear existing widgets
            
            #Show score label
            tk.Label(self.master, text=f"Your Score: {self.score} out of {len(questions)}", font=("Arial", 16), bg="light gray").pack(pady=50)
            
            #Restart button
            tk.Button(self.master, text="Restart Quiz", font=("Arial", 12, "bold"), bg="blue", fg="white", command=self.start_quiz).pack(pady=10)
            
            #Exit button
            tk.Button(self.master, text="Exit", font=("Arial", 12, "bold"), bg="pink", fg="white", command=self.master.quit).pack(pady=10)
            
        # -------CLEAR SCREEN-------
        def clear_screen(self):  #Clear all widgets from the window
            for widget in self.master.winfo_children():  #Iterate through all child widgets
                widget.destroy()  #Destroy each widget
                
# Run the application
root = tk.Tk() #Create the main window
app = QuizApp(root)  #Instantiate the QuizApp class
root.mainloop()  #Start the Tkinter event loop