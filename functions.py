import wikipediaapi as wk
import re

import wikipedia as wipi
import ollama as ol

import validator as vl

def search_wikipedia(topic): 
   
    # wiki = wk.Wikipedia(language='en', extract_format=wk.ExtractFormat.WIKI, user_agent="TestUser/1.0")
    
    
    wipi.set_user_agent("StudySprintApp/1.0 ")
    
    result=wipi.search(topic)
    if not result:
       return[]

    if result[0].lower()==topic.lower():
       result=result[1:6]
       return result   
    else: 
     result=result[0:5]
     return result
        
  


def fetch_summary(page_title):
     wiki = wk.Wikipedia(language='en', extract_format=wk.ExtractFormat.WIKI, user_agent="TestUser/1.0")
     page=wiki.page(page_title)
     summ=page.summary
     summary_text=re.split(r'[!?.]\s',summ)
     summary_text=". ".join(summary_text[:8])+'.'
   
     
     return summary_text
     



  
def generate_quiz(summary_text,topic_name):
  
    # Updated prompt to put the answer key at the bottom!
    prompt = f"""
    You are a strict academic quiz generator.
Create exactly 5 multiple-choice questions (MCQs) based ONLY on the text provided below about '{topic_name}'.

You MUST follow this exact format. Do not add any text before, after, or between the sections. No conversational filler, no explanations, no commentary,show answer in the end after quiz end.

---QUIZ START---
QUESTION 1
[Write the full question here]
A) [option text]
B) [option text]
C) [option text]
D) [option text]

QUESTION 2
[Write the full question here]
A) [option text]
B) [option text]
C) [option text]
D) [option text]

QUESTION 3
[Write the full question here]
A) [option text]
B) [option text]
C) [option text]
D) [option text]

QUESTION 4
[Write the full question here]
A) [option text]
B) [option text]
C) [option text]
D) [option text]

QUESTION 5
[Write the full question here]
A) [option text]
B) [option text]
C) [option text]
D) [option text]

---QUIZ END---

---ANSWER KEY---
1:A
2:B
3:C
4:D
5:A
---ANSWER KEY END---
Text:
{summary_text}
    """
    
    response = ol.generate(model='phi3', prompt=prompt)
    return response['response']






def parse_quiz(raw_text):
  def split_section(raw_text):
     
    
     quiz=re.search(r'---QUIZ START---(.*?)---QUIZ END---', raw_text, re.DOTALL)
     answer=re.search(r'---ANSWER KEY---(.*?)---ANSWER KEY END---', raw_text, re.DOTALL)
     if quiz and answer: 
        quiz_text=quiz.group(1).strip()
     
        answer_text=answer.group(1).strip()
        return quiz_text, answer_text
     else:
        return None ,None   
  def parse_answer(answer_text):
  
   try:
    answers=re.findall(r"\d:\s*([A-D])",answer_text)

    if  len(answers) != 5:
        print("Answer key does not have 5 answers")
        return answers,"wrong no of answers"

    else:
        
             return answers
            #  answers 
            
   except Exception as e:
    print(f"Error occurred while parsing answers: {e}")
  def parse_question(quiz_text):
    try:
      all_questions=[]
      blocks=re.split(r'QUESTION\s+\d+\s*', quiz_text) 
      for block in blocks[1:]:  #Skip the first empty block
        options=[]
        if block.strip():
          lines=block.strip().split('\n')

          question_text = lines[0].strip()

          if ":" in question_text:
           question_text = question_text.split(":", 1)[1].strip()
          
          # question_text=lines[0].strip().split(":", 1)[1].strip()# dirst one for maxstrip 1 and second to take the second part.
          # question_text=question_text.lstrip(":")#remove leading colon if present

          for line in lines[1:]:
            
            if line.startswith(('A)', 'B)', 'C)', 'D)')):
              option_text=line.strip()
          
            options.append(option_text)
        all_questions.append({"question":question_text,'options':options})

      return all_questions
    except Exception as e:
      print(f"Error occurred while parsing questions: {e}")
  def combine(all_questions,answers):
    try:
      for i,q_dict in enumerate(all_questions):
        if i < len(answers):
          q_dict["answer"]=answers[i]
        else:
          q_dict["answer"]=None
      return all_questions  
    except Exception as e:
      print(f"Error occurred while combining quiz data: {e}")
  # answer_text=[]    
  # def answer_getter(all_questions):
  #        try:
  #           if all_questions and isinstance(all_questions, list):
  #               for question in all_questions:
  #                   if 'answer' in question:
  #                       answer_letter = question['answer']
  #                       options = question.get('options', [])
  #                       for option in options:
  #                           if option.startswith(answer_letter):
  #                             answer_text.append(option)
  #                             break
  #               return option,all_questions
                    

        #  except Exception as e:
        #     return None,None


      
  if raw_text:
   questions,answer=split_section(raw_text)
   if questions and answer:
    parsed_answer=parse_answer(answer)
    parsed_questions=parse_question(questions)
    combined=combine(parsed_questions,parsed_answer)
    # answer_text=answer_getter(combined)
    return combined
   else:
    return None
    




      


# topic=input("Enter the word you want to test yourself with:")

# if not topic:
#     print("Plaese enter a valid topic next time")
# else:
#     response=search_wikipedia(topic)
#     if not response:
#      print("page not found")
#     else:
#      print(f"The word {topic}, may refer to many words select any of the number for better resuts:")
#      for r,res in enumerate(response):
#         print(f"{r+1}.{res}")    
#      chosen=input("Number please:")
#      if chosen.isdigit():
#         num=int(chosen)-1
#         if 0<=num<len(response):
#             chosen_title=response[num]
#             new_summary=fetch_summary(chosen_title)
#             print(f'Here is the info of {chosen_title}')
#             print(new_summary)
#             if len(new_summary.split())>=100:
             
#              quiz=generate_quiz(new_summary,chosen_title)
#              print("here is the quiz:")
#              print(quiz)
             
#              parsed=parse_quiz(quiz)
#              vlaid=vl.validator(parsed)
#              print(vlaid)
             
         
#             else:

#                 print("The summary is too short to generate a quiz.") 
            
#         else:
#            print('option not available')
#      else:
#         print('chose the digit')
      


def main():
    # Streamlit UI code
    # Calls all functions above
    pass

if __name__ == "__main__":

    main()

