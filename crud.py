from sqlalchemy.orm import Session
from models import User, Questions, Choice, Answers

def create_user(db: Session, name: str):
    user = User(name=name)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def create_question(db: Session, text: str):
    question = Questions(text=text)
    db.add(question)
    db.commit()
    db.refresh(question)
    return question

def add_choice(db: Session, question, text: str, is_correct=False):
    choice = Choice(text=text, is_correct=is_correct, question=question)
    db.add(choice)
    db.commit()
    db.refresh(choice)
    return choice

def list_questions(db: Session):
    return db.query(Questions).all()

def submit_answer(db: Session, user_id: int, question_id: int, choice_id: int):
    answer = Answers(user_id=user_id, question_id=question_id, choice_id=choice_id)
    db.add(answer)
    db.commit()
    db.refresh(answer)
    return answer

def calculate_score(db: Session, user_id: int):
    answers = db.query(Answers).filter(Answers.user_id == user_id).all()
    score = 0
    for answer in answers:
        if answer.choice.is_correct:
            score += 1
    return score

def get_unanswered_questions(db: Session, user_id: int):
    answered_ids = db.query(Answers.question_id).filter(Answers.user_id == user_id).all()
    answered_ids = [a[0] for a in answered_ids]
    return db.query(Questions).filter(Questions.id.notin_(answered_ids)).all()