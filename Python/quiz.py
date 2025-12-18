import json
import time
import random
import os

SCORES_FILE = "scores.json"
QUESTIONS_FILE = "questions.json"

def clear_screen():
    os.system('clear' if os.name != 'nt' else 'cls')

def load_questions():
    with open(QUESTIONS_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def load_scores():
    if os.path.exists(SCORES_FILE):
        with open(SCORES_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_scores(scores):
    with open(SCORES_FILE, 'w', encoding='utf-8') as f:
        json.dump(scores, f, ensure_ascii=False, indent=2)

def display_header():
    print("\n" + "="*60)
    print("          🎯 QUIZ INTERACTIF PYTHON 🎯")
    print("="*60)

def display_menu():
    display_header()
    print("\n  📋 MENU PRINCIPAL\n")
    print("  1. 🎮 Démarrer un quiz")
    print("  2. 🏆 Voir le classement")
    print("  3. 📚 Voir les catégories")
    print("  4. ❌ Quitter")
    print("\n" + "-"*60)

def get_categories(data):
    return list(data['categories'].keys())

def display_categories(data):
    clear_screen()
    display_header()
    print("\n  📚 CATÉGORIES DISPONIBLES\n")
    categories = get_categories(data)
    for i, cat in enumerate(categories, 1):
        count = len(data['categories'][cat])
        print(f"  {i}. {cat} ({count} questions)")
    print("\n" + "-"*60)
    input("\n  Appuyez sur Entrée pour revenir au menu...")

def select_category(data):
    categories = get_categories(data)
    print("\n  📂 SÉLECTION DE CATÉGORIE\n")
    print("  0. Toutes les catégories (mélange)")
    for i, cat in enumerate(categories, 1):
        count = len(data['categories'][cat])
        print(f"  {i}. {cat} ({count} questions)")
    
    while True:
        try:
            choice = int(input("\n  Votre choix: "))
            if choice == 0:
                return "Toutes"
            elif 1 <= choice <= len(categories):
                return categories[choice - 1]
            else:
                print("  ⚠️ Choix invalide!")
        except ValueError:
            print("  ⚠️ Veuillez entrer un nombre!")

def get_questions_for_category(data, category):
    if category == "Toutes":
        all_questions = []
        for cat, questions in data['categories'].items():
            for q in questions:
                q_copy = q.copy()
                q_copy['category'] = cat
                all_questions.append(q_copy)
        return all_questions
    else:
        questions = []
        for q in data['categories'][category]:
            q_copy = q.copy()
            q_copy['category'] = category
            questions.append(q_copy)
        return questions

def select_timer():
    print("\n  ⏱️ TIMER PAR QUESTION\n")
    print("  0. Pas de timer")
    print("  1. 10 secondes")
    print("  2. 15 secondes")
    print("  3. 20 secondes")
    print("  4. 30 secondes")
    
    timers = {0: None, 1: 10, 2: 15, 3: 20, 4: 30}
    
    while True:
        try:
            choice = int(input("\n  Votre choix: "))
            if choice in timers:
                return timers[choice]
            else:
                print("  ⚠️ Choix invalide!")
        except ValueError:
            print("  ⚠️ Veuillez entrer un nombre!")

def select_num_questions(max_questions):
    print(f"\n  📊 NOMBRE DE QUESTIONS (max: {max_questions})\n")
    
    while True:
        try:
            choice = input(f"  Combien de questions ? (1-{max_questions}, ou Entrée pour toutes): ")
            if choice == "":
                return max_questions
            choice = int(choice)
            if 1 <= choice <= max_questions:
                return choice
            else:
                print(f"  ⚠️ Veuillez entrer un nombre entre 1 et {max_questions}!")
        except ValueError:
            print("  ⚠️ Veuillez entrer un nombre valide!")

def ask_question(question, q_num, total, timer_seconds=None):
    clear_screen()
    display_header()
    
    print(f"\n  Question {q_num}/{total}")
    if 'category' in question:
        print(f"  Catégorie: {question['category']} | Difficulté: {question['difficulty']}")
    print("\n" + "-"*60)
    print(f"\n  {question['question']}\n")
    
    for i, option in enumerate(question['options']):
        print(f"    {i + 1}. {option}")
    
    print("\n" + "-"*60)
    
    if timer_seconds:
        print(f"\n  ⏱️ Temps restant: {timer_seconds} secondes")
        start_time = time.time()
        
        while True:
            remaining = timer_seconds - (time.time() - start_time)
            if remaining <= 0:
                print("\n  ⏰ Temps écoulé!")
                return None
            
            try:
                answer = input(f"\n  Votre réponse (1-4): ")
                if answer == "":
                    continue
                answer = int(answer)
                if 1 <= answer <= 4:
                    return answer - 1
                else:
                    print("  ⚠️ Choisissez entre 1 et 4!")
            except ValueError:
                print("  ⚠️ Veuillez entrer un nombre!")
    else:
        while True:
            try:
                answer = input("\n  Votre réponse (1-4): ")
                if answer == "":
                    continue
                answer = int(answer)
                if 1 <= answer <= 4:
                    return answer - 1
                else:
                    print("  ⚠️ Choisissez entre 1 et 4!")
            except ValueError:
                print("  ⚠️ Veuillez entrer un nombre!")

def display_result(is_correct, correct_answer, user_answer, options):
    if is_correct:
        print("\n  ✅ CORRECT! Bravo!")
    elif user_answer is None:
        print(f"\n  ⏰ Temps écoulé! La bonne réponse était: {options[correct_answer]}")
    else:
        print(f"\n  ❌ Incorrect! La bonne réponse était: {options[correct_answer]}")
    
    input("\n  Appuyez sur Entrée pour continuer...")

def run_quiz(data):
    clear_screen()
    display_header()
    
    category = select_category(data)
    questions = get_questions_for_category(data, category)
    
    if not questions:
        print("\n  ⚠️ Aucune question disponible dans cette catégorie!")
        input("\n  Appuyez sur Entrée pour revenir au menu...")
        return
    
    num_questions = select_num_questions(len(questions))
    timer = select_timer()
    
    random.shuffle(questions)
    questions = questions[:num_questions]
    
    score = 0
    errors = []
    
    for i, q in enumerate(questions, 1):
        user_answer = ask_question(q, i, num_questions, timer)
        is_correct = user_answer == q['answer']
        
        if is_correct:
            score += 1
        else:
            errors.append({
                'question': q['question'],
                'your_answer': q['options'][user_answer] if user_answer is not None else "Temps écoulé",
                'correct_answer': q['options'][q['answer']],
                'category': q.get('category', 'N/A')
            })
        
        display_result(is_correct, q['answer'], user_answer, q['options'])
    
    display_final_results(score, num_questions, errors, category)

def display_final_results(score, total, errors, category):
    clear_screen()
    display_header()
    
    percentage = (score / total) * 100
    
    print("\n  🏁 RÉSULTATS FINAUX\n")
    print(f"  Catégorie: {category}")
    print(f"  Score: {score}/{total} ({percentage:.1f}%)")
    
    if percentage == 100:
        print("\n  🎉 PARFAIT! Vous êtes un champion!")
    elif percentage >= 80:
        print("\n  🌟 Excellent! Très bon score!")
    elif percentage >= 60:
        print("\n  👍 Bien joué! Continuez comme ça!")
    elif percentage >= 40:
        print("\n  📚 Pas mal, mais vous pouvez faire mieux!")
    else:
        print("\n  💪 Continuez à réviser, vous progresserez!")
    
    print("\n" + "-"*60)
    
    name = input("\n  Entrez votre nom pour le classement: ").strip()
    if name:
        scores = load_scores()
        scores.append({
            'name': name,
            'score': score,
            'total': total,
            'percentage': percentage,
            'category': category,
            'date': time.strftime("%Y-%m-%d %H:%M")
        })
        scores.sort(key=lambda x: x['percentage'], reverse=True)
        scores = scores[:10]
        save_scores(scores)
        print("\n  ✅ Score enregistré!")
    
    if errors:
        review = input("\n  Voulez-vous réviser vos erreurs? (o/n): ").lower()
        if review == 'o':
            review_errors(errors)

def review_errors(errors):
    clear_screen()
    display_header()
    
    print("\n  📝 RÉVISION DES ERREURS\n")
    print("-"*60)
    
    for i, error in enumerate(errors, 1):
        print(f"\n  {i}. {error['question']}")
        print(f"     Catégorie: {error['category']}")
        print(f"     ❌ Votre réponse: {error['your_answer']}")
        print(f"     ✅ Bonne réponse: {error['correct_answer']}")
        print()
    
    print("-"*60)
    input("\n  Appuyez sur Entrée pour revenir au menu...")

def display_leaderboard():
    clear_screen()
    display_header()
    
    scores = load_scores()
    
    print("\n  🏆 CLASSEMENT DES MEILLEURS SCORES\n")
    print("-"*60)
    
    if not scores:
        print("\n  Aucun score enregistré pour le moment!")
    else:
        print(f"\n  {'Rang':<6}{'Nom':<15}{'Score':<12}{'%':<8}{'Catégorie':<15}{'Date'}")
        print("  " + "-"*70)
        
        medals = ["🥇", "🥈", "🥉"]
        for i, s in enumerate(scores):
            rank = medals[i] if i < 3 else f" {i+1}."
            print(f"  {rank:<6}{s['name']:<15}{s['score']}/{s['total']:<9}{s['percentage']:.1f}%{'':<3}{s['category']:<15}{s['date']}")
    
    print("\n" + "-"*60)
    input("\n  Appuyez sur Entrée pour revenir au menu...")

def main():
    data = load_questions()
    
    while True:
        clear_screen()
        display_menu()
        
        try:
            choice = input("\n  Votre choix: ")
            
            if choice == '1':
                run_quiz(data)
            elif choice == '2':
                display_leaderboard()
            elif choice == '3':
                display_categories(data)
            elif choice == '4':
                clear_screen()
                print("\n  👋 Merci d'avoir joué! À bientôt!\n")
                break
            else:
                print("\n  ⚠️ Choix invalide!")
                time.sleep(1)
        except KeyboardInterrupt:
            clear_screen()
            print("\n  👋 Au revoir!\n")
            break

if __name__ == "__main__":
    main()
