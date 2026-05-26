from database import Base, engine, get_db
from crud import create_question, add_choice

Base.metadata.create_all(bind=engine)

db = get_db()

q1 = create_question(db, text="Dar Python baraye sakhtan liste az kodam alamat estefade mishavad?")
add_choice(db, q1, text="()", is_correct=False)
add_choice(db, q1, text="[]", is_correct=True)
add_choice(db, q1, text="{}", is_correct=False)
add_choice(db, q1, text="<>", is_correct=False)

q2 = create_question(db, text="Baraye tarife tabe dar Python az kodam kalame estefade mishavad?")
add_choice(db, q2, text="func", is_correct=False)
add_choice(db, q2, text="define", is_correct=False)
add_choice(db, q2, text="def", is_correct=True)
add_choice(db, q2, text="fun", is_correct=False)

q3 = create_question(db, text="Comment dar Python ba kodam alamat shoru mishavad?")
add_choice(db, q3, text="//", is_correct=False)
add_choice(db, q3, text="/*", is_correct=False)
add_choice(db, q3, text="#", is_correct=True)
add_choice(db, q3, text="--", is_correct=False)

q4 = create_question(db, text="Baraye chap khoroji dar Python az kodam tabe estefade mishavad?")
add_choice(db, q4, text="write()", is_correct=False)
add_choice(db, q4, text="print()", is_correct=True)
add_choice(db, q4, text="show()", is_correct=False)
add_choice(db, q4, text="display()", is_correct=False)

print("Soalat ba movafaqiat ezafe shodand!")