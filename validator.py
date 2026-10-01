qu1=[
    {
        "question": "What is the capital of Pakistan?",
        "options": [
            "A) Islamabad",
            "B) Karachi",
            "C) Lahore",
            "D) Peshawar"
        ],
        "answer": "A"
    }
]
qu2=[
    {
        "question": "What is 2 + 2?",
        "options": [
            "A) 3",
            "B) 4",
            "C) 5",
            "D) 6"
        ]
    }
]
qu3=[
    {
        "question": "Which is a fruit?",
        "options": [
            "A) Apple",
            "B) Apple",
            "C) Banana",
            "D) Orange"
        ],
        
    }
]
qu4=[
    {
        "question": "Largest planet?",
        "options": [
            "A) Earth",
            "B) Jupiter",
            "C) Mars"
        ],
        "answer": "B"
    }
]
qu4=[
    {
        "question": "Largest planet?",
        "options": [
            "A) Earth",
            "B) Jupiter",
            "C) Mars"
        ],
       
    }
]


que=[qu1,qu2,qu3,qu4]

def validator(all_quiz):

    def validate_quiz(all_quiz):
        errors = []
        valid_questions = []
        try:
            if not all_quiz:
                errors.append({"Valid": False, "status": "Quiz data is empty"})
                return {
                    "errors": errors,
                    "valid_questions": [],
                    "total_question": 0,
                }

            for index, block in enumerate(all_quiz, start=1):
                validity = True

                if isinstance(block, list):
                    if block and isinstance(block[0], dict):
                        question_block = block[0]
                    else:
                        validity = False
                        errors.append({"question_number": index, "reason": "invalid block"})
                        continue
                elif isinstance(block, dict):
                    question_block = block
                else:
                    validity = False
                    errors.append({"question_number": index, "reason": "invalid block"})
                    continue

                if not question_block.get("question"):
                    validity = False
                    errors.append({"question_number": index, "reason": "No question"})

                options = question_block.get("options")
                if not options:
                    validity = False
                    errors.append({"question_number": index, "reason": "No options"})
                elif len(options) != 4:
                    validity = False
                    errors.append({"question_number": index, "reason": "options not 4"})
                elif len(options) != len(set(options)):
                    validity = False
                    errors.append({"question_number": index, "reason": "duplicate options"})

                answer = question_block.get("answer")
                if answer:
                    if options and not any(
                        str(opt).startswith(f"{answer})") or str(opt) == answer
                        for opt in options
                    ):
                        validity = False
                        errors.append({"question_number": index, "reason": "no answer"})
                else:
                    validity = False
                    errors.append({"question_number": index, "reason": "no answer"})

                if validity:
                    valid_questions.append(question_block)

            return {
                "errors": errors,
                "valid_questions": valid_questions,
                "total_question": len(all_quiz),
            }

        except Exception as e:
            return {"errors": [{"reason": str(e)}], "valid_questions": [], "total_question": len(all_quiz)}

    def repoter(result):
        try:
            if result:
                valid_questions = result.get("valid_questions", [])
                errors = result.get("errors", [])
                total_question = result.get("total_question", 0)

                removed = total_question - len(valid_questions)
                if len(valid_questions) >= 3:
                    quiz_valid = True
                    warnings = f"{removed} Questions were removed during validation"
                else:
                    quiz_valid = False
                    warnings = "Not enough valid questions were generated. Please try again."

                report = {
                    "Valid_Questions": valid_questions,
                    "Errors": errors,
                    "Quiz_valid": quiz_valid,
                    "Warnings": warnings,
                }
                return report

            return {
                "Valid_Questions": [],
                "Errors": [],
                "Quiz_valid": False,
                "Warnings": "No result returned",
            }

        except Exception as e:
            return {"Valid_Questions": [], "Errors": [str(e)], "Quiz_valid": False, "Warnings": "Error occurred during validation"}

    valid_quiz = validate_quiz(all_quiz)
    return repoter(valid_quiz)


# val = validator()
# print(val)