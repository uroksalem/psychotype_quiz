import random
import time
             #1
class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.notes = []

class Flashcard:
    def __init__(self, question, answer):
        self.question = question
        self.answer = answer
             #2
class StudyApp:
    def __init__(self):
        self.users = []
        self.cards = []
        self.current_user = None

    def register(self):
        print("\n" + "=" * 40)
        print(" РЕГИСТРАЦИЯ НОВОГО ПОЛЬЗОВАТЕЛЯ ")
        print("=" * 40)
        username = input("Введите имя пользователя: ")
        for user in self.users:
            if user.username == username:
                print("\nОшибка: Пользователь с таким именем уже существует!")
                return
        password = input("Придумайте пароль (от 5 символов): ")
        if len(password) < 5:
            print("\n Ошибка: Пароль слишком короткий! ")
            return
        if not (password. isascii() and password.isalnum()):
            print("\n Ошибка: Разрешены только латинские буквы и цифры")
            return
        new_user = User(username, password)
        self.users.append(new_user)
        print(f"\n Пользователь {username} успешно зарегестрирван")

    def login(self):
        print("\n" + "=" * 40)
        print(" ВХОД В СИСТЕМУ STUDYAPP ")
        print("=" * 40)
        username = input("Имя пользователя: ")
        password = input("Пароль: ")
        for user in self.users:
            if user.username == username:
                if user.password == password:
                    print(f"\nУспешный вход! Добро пожаловать, {username}!")
                    self.current_user = user
                    self.user_menu()
                    return
                else:
                    print("\nОшибка: Неверный пароль!")
                    return
        print("\nОшибка: Пользователь не найден!")

    def add_card(self):
        print("\n" + "=" * 40)
        print(" ДОБАВЛЕНИЕ НОВОЙ КАРТОЧКИ ")
        print("=" * 40)
        question = input("Введите вопрос: ")
        answer = input("Введите правильный ответ: ")
        new_card = Flashcard(question, answer)
        self.cards.append(new_card)
        print("\nКарточка успешно добавлена в базу данных! ")

    def random_card(self):
        print("\n" + "—" * 40)
        print(" СЛУЧАЙНАЯ КАРТОЧКА ДЛЯ ПОВТОРЕНИЯ ")
        print("—"*40)
        if not self.cards:
            print("У вас пока нет созданных карточек.")
            return
        random_card = random.choice(self.cards)
        print(f"Вопрос:{random_card.question}")
        print("—" * 40)
        input("Нажмите [ENTER] чтобы увидеть ответ... ")
        print(f"Правильный ответ:{random_card.answer}")
        print("—" * 40)

    def start_quiz(self):
        print("ИНТЕРАКТИВНАЯ ВИКТОРИНА НАЧИНАЕТСЯ!")
        if not self.cards:
            print("У вас пока нет карточек.")

        score = 0
        quiz_cards = self.cards.copy()
        random.shuffle(quiz_cards)
        print("У вас есть 30 секунд чтобы дать ответ")
        input("Нажмите [ENTER] чтобы начать викторину")
        for card in quiz_cards:
            print(f"\nВопрос:{card.question}")
                    #time
            start_time = time.time()
            user_answer = input()
            end_time = time.time()
            time_taken = end_time - start_time
            if time_taken > 30:
                 print(f"Время вышло! Вы думали {round(time_taken, 1)} пока отвечали на вопрос (ограничение 30 sec.) очко не засчитано")
                 print(f"Правильный ответ: {card.answer}")
                 continue
            if user_answer.strip().lower() == card.answer.strip().lower():
                print("Правильно!")
                score += 1
            else:
                print(f"Неправильно! Правильный ответ: {card.answer}")
        print("Викторина завершена!")
        print(f"Ваш финальный счёт:{score} из {len(self.cards)} карточек")

    def add_note(self):
        print("Adding new note")
        text_note = input("Add the text of the note: ")
        self.current_user.notes.append(text_note)
        print("Note added")

    def show_notes(self):
        print("\n===Your notes: ===")
        if not self.current_user.notes:
            print("No notes")
            return False
        for idx, note in enumerate(self.current_user.notes, 1):
            print(f"{idx}. {note}")
        return True

    def edit_note(self):
        print("Editing note")
        if not self.show_notes():
            return
        try:
            choice = int(input("Add the number of the note you want to edit: ")) - 1
            if 0 <= choice < len(self.current_user.notes):
                print(f"Old text: {self.current_user.notes[choice]}")
                new_text = input("Add the new text: ")
                self.current_user.notes[choice] = new_text
                print("Note edited")
            else:
                print("Invalid number")
        except ValueError:
            print("Error! Please, use valid number.")

    def delete_note(self):
        print("\nDeleting note")
        if not self.show_notes():
            return
        try:
            choice = int(input("Add the number of the note you want to delete: ")) - 1
            if 0 <= choice < len(self.current_user.notes):
                removed = self.current_user.notes.pop(choice)
                print(f"Note {removed} deleted")
            else:
                print("Invalid number")
        except ValueError:
                print("Error! Please, use valid number.")

    def user_menu(self):

        menu_actions = {
            '1': self.add_card,
            '2': self.random_card,
            '3': self.start_quiz,
            '5': self.add_note,
            '6': self.show_notes,
            '7': self.edit_note,
            '8': self.delete_note
        }
        while True:
            print(f"\n=== {self.current_user.username} User menu: ===")
            print("1. Add new card")
            print("2. Get random card")
            print("3. Start quiz")
            print("4. Exit")
            print("5. Add new note")
            print("6. Show notes")
            print("7. Edit note")
            print("8. Delete note")
            choice = input("Выберите действие(1-8): ")
            if choice == '4':
                print(f"До свидания {self.current_user}")
                self.current_user = None
                break
            action = menu_actions.get(choice)
            if action:
                action()
            else:
                print("Error")

    def start(self):
        while True:
            print("\n=== StudyApp ===")
            print("1. Регистрация")
            print("2. Вход")
            print("3. Выход")

            choice = input("Выберите действие(1-3): ")
            if choice == '1':
                self.register()
            elif choice == '2':
                self.login()
            elif choice == '3':
                print("bb")
                break
            else:
                print("no")
             #3
if __name__ == '__main__':
    app = StudyApp()
    app.start()
