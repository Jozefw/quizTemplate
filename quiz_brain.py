class QuizBrain:
    def __init__(self,question_list):
        self.q_num = 0
        self.score = 0
        self.question_list = question_list
    
    def still_has_questions(self):
        return self.q_num < len(self.question_list)
            
        
    def next_questions(self):
        current_question = self.question_list[self.q_num]
        self.q_num += 1
        users_answer = input(f"Q.{self.q_num}: {current_question.text} (True/False): ")
        self.check_answer(users_answer, current_question.answer)
        

    def check_answer(self, users_answer, correct_answer):
        if(users_answer.lower() == correct_answer.lower()):
            print("Correct Answer")
            self.score += 1   
        else:
            print("Wrong Answer")
        print(f"The correct answer was; {correct_answer}")
        print(f"Your score is: {self.score} Out of {self.q_num}")