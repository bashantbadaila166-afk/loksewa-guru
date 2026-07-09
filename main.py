import flet as ft

def main(page: ft.Page):
    page.title = "Loksewa Guru"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    gk_questions = [
        {"q": "What is the capital city of Nepal?", "options": ["Kathmandu", "Pokhara", "Lalitpur", "Bhaktapur"], "answer": "Kathmandu"},
        {"q": "Which is the highest peak in the world?", "options": ["K2", "Mount Everest", "Kangchenjunga", "Lhotse"], "answer": "Mount Everest"},
        {"q": "Which is the longest highway of Nepal?", "options": ["Mahendra Highway", "Prithvi Highway", "BP Highway", "Tribhuvan Highway"], "answer": "Mahendra Highway"},
        {"q": "In which district is Rara Lake located?", "options": ["Mugu", "Dolpa", "Humla", "Jumla"], "answer": "Mugu"}
    ]
    
    iq_questions = [
        {"q": "Complete the series: 2, 4, 6, 8, ?", "options": ["9", "10", "11", "12"], "answer": "10"},
        {"q": "If CAT is 3120, what is DOG?", "options": ["4157", "4156", "3157", "4257"], "answer": "4157"}
    ]
    
    current_index = 0
    score = 0
    questions = []

    title_text = ft.Text("LOKSEWA GURU", size=32, weight=ft.FontWeight.BOLD, color="blue")
    welcome_text = ft.Text("Choose a Category:", size=20)
    
    def check_ans(e, selected, correct):
        nonlocal score, current_index
        if selected == correct:
            score += 1
            page.snack_bar = ft.SnackBar(ft.Text("Correct Answer!"), bgcolor="green")
        else:
            page.snack_bar = ft.SnackBar(ft.Text(f"Wrong! Correct was: {correct}"), bgcolor="red")
        page.snack_bar.open = True
        current_index += 1
        load_q()

    def load_q():
        if current_index < len(questions):
            q_data = questions[current_index]
            page.views.controls = [
                ft.Text(f"Score: {score}", size=18, weight="bold"),
                ft.Text(q_data["q"], size=22, weight="bold"),
                ft.ElevatedButton(q_data["options"][0], on_click=lambda e: check_ans(e, q_data["options"][0], q_data["answer"]), width=300),
                ft.ElevatedButton(q_data["options"][1], on_click=lambda e: check_ans(e, q_data["options"][1], q_data["answer"]), width=300),
                ft.ElevatedButton(q_data["options"][2], on_click=lambda e: check_ans(e, q_data["options"][2], q_data["answer"]), width=300),
                ft.ElevatedButton(q_data["options"][3], on_click=lambda e: check_ans(e, q_data["options"][3], q_data["answer"]), width=300),
            ]
        else:
            page.views.controls = [
                ft.Text("Quiz Finished!", size=28, weight="bold", color="green"),
                ft.Text(f"Your Total Score: {score}/{len(questions)}", size=22),
                ft.ElevatedButton("Go to Home", on_click=go_home, width=200)
            ]
        page.update()

    def go_home(e):
        page.views.controls = [title_text, welcome_text, ft.Container(height=20), gk_btn, iq_btn]
        page.update()

    def start_quiz(category):
        nonlocal current_index, score, questions
        current_index = 0
        score = 0
        if category == 'gk':
            questions = gk_questions
        else:
            questions = iq_questions
        load_q()

    gk_btn = ft.ElevatedButton("1. General Knowledge (GK)", on_click=lambda e: start_quiz('gk'), bgcolor="blue", color="white", width=250, height=50)
    iq_btn = ft.ElevatedButton("2. IQ Test", on_click=lambda e: start_quiz('iq'), bgcolor="orange", color="white", width=250, height=50)
    
    page.views.append(
        ft.View(
            controls=[
                title_text,
                welcome_text,
                ft.Container(height=20),
                gk_btn,
                iq_btn
            ],
            vertical_alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )
    page.update()

ft.app(target=main)
