from database import Base, engine, get_db
from crud import create_user, list_questions, submit_answer, calculate_score
from models import User, Questions, Choice, Answers

Base.metadata.create_all(bind=engine)

db = get_db()

print('='*40)
print('      Mini Quiz')
print('='*40)
print('Lotfan esmet ro vared kon:')

name = input('Esm: ')
user = create_user(db, name=name)

questions = list_questions(db)

for q in questions:
    print('\n' + '-'*40)
    print(f'Soal: {q.text}')
    for c in q.choice:
        print(f'  {c.id} - {c.text}')
    
    answer = input('Shomare gazine ro vared kon: ')
    submit_answer(db, user_id=user.id, question_id=q.id, choice_id=int(answer))

score = calculate_score(db, user_id=user.id)
print('\n' + '='*40)
print(f'Natije: {score} az {len(questions)} soal dorost javab dadi!')
print('='*40)