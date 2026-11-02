# from re import I
# from sys import exception
import streamlit as st

import re 
import functions as fs
import validator as vl



if "topics" not in st.session_state:
    st.session_state.topics = None

if "summary" not in st.session_state:
    st.session_state.summary = None

if "pop_up" not in st.session_state:
    st.session_state.pop_up= False

if "status" not in st.session_state:
    st.session_state.status = "Search"

if "quiz" not in st.session_state:
    st.session_state.quiz= None

if "User_answer" not in st.session_state:
    st.session_state.User_answer = None

if "topic" not in st.session_state:
    st.session_state.topic = None

if "actual_answer" not in st.session_state:
    st.session_state.actual_answer=None

if "answer_text" not in st.session_state:
    st.session_state.answer_text=None

if "letters" not in st.session_state:
    st.session_state.letter=None    

if "quiz_found" not in st.session_state:
    st.session_state.quiz_found=None

if "auto_open_summary" not in st.session_state:
    st.session_state.auto_open_summary = False


answers=[]
actual_answer=[]


st.title("Study Parse")

with st.sidebar:
    st.header("Settings")
    st.checkbox(
        "Auto-open summary popup",
        key="auto_open_summary",
        help="Turn this off to stop the overview dialog from opening every time a summary is ready. You can still open it with View summary.",
    )
try:
  if st.session_state.status == "Search":
    col1, col2 = st.columns([2, 1], vertical_alignment="bottom")
    with col1:
        topic = st.text_input(
            "Enter the topic you want",
            placeholder="e.g:Mercury",
            label_visibility="visible",
        )

    contain = st.container()
    with col2:
        btn1 = st.button("Submit")
    if btn1:

        if topic.strip():
            with contain.spinner("Searching..."):
                st.session_state.topics = fs.search_wikipedia(topic)

    if st.session_state.topics:
        st.session_state.topic = contain.radio(
            label="Chose the correct topic option and press generate",
            options=st.session_state.topics,
        )

        btn2 = st.button("Generate")

        if btn2:
            st.session_state.status = "Summary"
            st.rerun()

# This worked now adding the summary staus

    


  elif st.session_state.status == "Summary":
    if st.session_state.summary==None:
      if st.session_state.auto_open_summary:
        st.session_state.pop_up=True
      with st.spinner("Summary is being ready"):
       st.session_state.summary = fs.fetch_summary(st.session_state.topic)

 

    def close_summary_popup():
       st.session_state.pop_up = False

    @st.dialog("OverView",width="large", on_dismiss=close_summary_popup)
    def popup_window():
       st.write(st.session_state.summary)
       if st.button("Close"):
         st.session_state.pop_up = False
         st.rerun()     

    
    if st.session_state.pop_up==True:
      popup_window()
      # One-shot: do not reopen on later reruns (quiz radios, Generate, etc.)
      st.session_state.pop_up = False


    btn3 = st.button("View summary")
    if btn3:
        st.session_state.pop_up=True  
        st.rerun()
    btn4 = st.button("Back",key="Back_from_summary")
    if btn4:
        st.session_state.status = "Search" 
        st.session_state.summary = None
        st.session_state.quiz = None
        st.session_state.quiz_found = None
        st.session_state.pop_up = False
        st.session_state.User_answer = None
        st.session_state.actual_answer = None
        st.rerun()
        
    
    @st.cache_data(max_entries=10)
    def quiz_generation(summary,topic):
      if st.session_state.quiz is not None:
        return st.session_state.quiz
      elif st.session_state.quiz is None:  
       with st.spinner("Generating quiz with Ollama..."):

            
         raw_quiz = fs.generate_quiz(summary,topic)
         parsed = fs.parse_quiz(raw_quiz)
         
         
         if parsed:
           validated = vl.validator(parsed)
        #    st.write(validated)
           return validated
         else:
            return None  
    
    
            
    def quiz_display(validated):     
            if validated['Quiz_valid']==True:
             st.write("Quiz is perfect")
            
             for i,q in enumerate(st.session_state.quiz["Valid_Questions"]):
              st.radio(label=f"Q{i+1}:{q['question']}",options=q["options"],key=f"q1_{i}")  
     
            elif validated['Quiz_valid']==False:
            #  print(st.session_state.quiz["Valid_Questions"])
             st.error(st.session_state.quiz["Warnings"])
            #  st.json(st.session_state.quiz["Errors"]) 
             btn_ret=st.form_submit_button("Retry",key="retry_buttn")
             if btn_ret:
                st.session_state.quiz = None
                st.session_state.quiz_found = None
                quiz_generation.clear()
                st.rerun()


            #  print(type(validated))
         
     
    def answer_getter(report):
      texts = []
      if not report or not isinstance(report, dict):
        return texts
      for question in report.get("Valid_Questions", []):
        letter = question.get("answer")
        if not letter:
            continue
        for option in question.get("options", []):
            if str(option).startswith(f"{letter})"):
                texts.append(option)
                break
      return texts

# ---------------------------------------------------------------#
   

    with st.form("Submitton"):
     if st.session_state.quiz_found is None:

         st.session_state.quiz_found=quiz_generation(st.session_state.summary,st.session_state.topic)
     
         answer_text=answer_getter(st.session_state.quiz_found)
         st.session_state.answer_text=answer_text

         st.session_state.quiz=st.session_state.quiz_found  
         
     quiz_display(st.session_state.quiz)
  
     btn8=st.form_submit_button("Submit answer")  
      
     if btn8:
            
          
        # st.session_state.pop_up=False
           for index,quiz in enumerate(st.session_state.quiz["Valid_Questions"]):
            answers.append(st.session_state[f'q1_{index}'])
            actual_answer.append(quiz['answer'])

        #    alphabet=[answers.split(r"[A-D]\)\s*",1)[0]for answer in answers]
        #    letter=[answers.split(r"[A-D]\)\s*",1)[1]for answer in answers]

            letter = [answer.split(")", 1)[0]  for answer in answers]   
            alphabet = [answer.split(")", 1)[1] for answer in answers]        

           st.session_state.letters=letter
           st.session_state.User_answer=alphabet
           st.session_state.actual_answer=actual_answer
        #    actual_answer_text=actual_answer.split(")",1)[1]
           print("-------")
           print(answers)
           print(st.session_state.letters)
           print(st.session_state.User_answer)
           print(st.session_state.actual_answer)

           st.session_state.status="Submitton"
           st.rerun()





  elif st.session_state.status=="Submitton":
   
    results=[]
    
    with st.spinner("Checking your answers..."):
        # st.session_state.pop_up=False
        # for index,quiz in enumerate(st.session_state.quiz["Valid_Questions"]):
        #  answers.append(st.session_state[f'q1_{index}'])
        #  actual_answer.append(quiz['answer'])

        #    alphabet=[answers.split(r"[A-D]\)\s*",1)[0]for answer in answers]
        #    letter=[answers.split(r"[A-D]\)\s*",1)[1]for answer in answers]

        #  letter = [answer.split(")", 1)[0]  for answer in answers]   
        #  alphabet = [answer.split(")", 1)[1] for answer in answers]        

        #  st.session_state.letters=letter
        #  st.session_state.User_answer=alphabet
        #  st.session_state.actual_answer=actual_answer
        # #    actual_answer_text=actual_answer.split(")",1)[1]
        #  print("-------")
        #  print(answers)
        #  print(st.session_state.letters)
        #  print(st.session_state.User_answer)
        #  print(st.session_state.actual_answer)

        # st.session_state.status="Submitton"
        #    st.rerun()
        for i in range(len(st.session_state.User_answer)):
      
         results.append({"Question":st.session_state.quiz['Valid_Questions'][i]['question'],
                         "User_Answer":st.session_state.User_answer[i],
                         "Actual_Answer":st.session_state.answer_text[i],
                         "Result":"✅"if st.session_state.actual_answer[i]==st.session_state.letters[i] else"❌"})
        st.write(len(st.session_state.User_answer))
        st.table(results)
    #  btn6=st.button("Back TO Menu",key="back_from_submitton")
    # if btn6:
    #     st.session_state.status="search"
    #     st.session_state.summary = None
    #     st.session_state.quiz = None
    #     st.session_state.User_answer = None
    #     st.session_state.actual_answer = None
    #     st.rerun()
        btn6=st.button("Back ",key="back_from_submitton")
        if btn6:
         st.session_state.status="Summary"
        # st.session_state.summary = None
        # st.session_state.quiz = None
        # st.session_state.User_answer = None
        # st.session_state.actual_answer = None
         st.rerun()

except Exception as e:
    st.error(f"An error occured:{e}")
    str=st.button("Retry")
    if str:
        st.session_state.status='Summary'
        st.session_state.quiz_found=None
        st.rerun()
  
    

    

   

    
    
    
