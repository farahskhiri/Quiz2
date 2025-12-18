from flask import Flask, jsonify, request, render_template
import json
import os
import random
from datetime import datetime

app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False

SCORES_FILE = "scores.json"
QUESTIONS_FILE = "questions.json"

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

def save_questions(data):
    with open(QUESTIONS_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/categories')
def get_categories():
    data = load_questions()
    categories = []
    for name, questions in data['categories'].items():
        categories.append({
            'name': name,
            'count': len(questions)
        })
    return jsonify(categories)

@app.route('/api/questions')
def get_questions():
    data = load_questions()
    category = request.args.get('category', 'all')
    limit = request.args.get('limit', type=int)
    
    questions = []
    
    if category == 'all':
        for cat_name, cat_questions in data['categories'].items():
            for i, q in enumerate(cat_questions):
                questions.append({
                    'id': f"{cat_name}_{i}",
                    'category': cat_name,
                    'question': q['question'],
                    'options': q['options'],
                    'answer': q['answer'],
                    'difficulty': q['difficulty']
                })
    else:
        if category in data['categories']:
            for i, q in enumerate(data['categories'][category]):
                questions.append({
                    'id': f"{category}_{i}",
                    'category': category,
                    'question': q['question'],
                    'options': q['options'],
                    'answer': q['answer'],
                    'difficulty': q['difficulty']
                })
    
    random.shuffle(questions)
    
    if limit and limit > 0:
        questions = questions[:limit]
    
    return jsonify(questions)

@app.route('/api/leaderboard')
def get_leaderboard():
    scores = load_scores()
    return jsonify(scores[:10])

@app.route('/api/questions', methods=['POST'])
def add_question():
    data = request.get_json()
    
    required = ['question', 'options', 'answer', 'category']
    if not data or not all(k in data for k in required):
        return jsonify({'error': 'Missing required fields'}), 400
    
    if len(data['options']) != 4:
        return jsonify({'error': 'Must have exactly 4 options'}), 400
    
    if not isinstance(data['answer'], int) or data['answer'] < 0 or data['answer'] > 3:
        return jsonify({'error': 'Answer must be 0, 1, 2, or 3'}), 400
    
    questions_data = load_questions()
    category = data['category']
    
    if category not in questions_data['categories']:
        questions_data['categories'][category] = []
    
    new_question = {
        'question': data['question'],
        'options': data['options'],
        'answer': data['answer'],
        'difficulty': data.get('difficulty', 'moyen')
    }
    
    questions_data['categories'][category].append(new_question)
    save_questions(questions_data)
    
    return jsonify({'success': True, 'message': 'Question ajoutee avec succes'})

@app.route('/api/questions/<category>/<int:index>', methods=['DELETE'])
def delete_question(category, index):
    questions_data = load_questions()
    
    if category not in questions_data['categories']:
        return jsonify({'error': 'Category not found'}), 404
    
    if index < 0 or index >= len(questions_data['categories'][category]):
        return jsonify({'error': 'Question not found'}), 404
    
    questions_data['categories'][category].pop(index)
    save_questions(questions_data)
    
    return jsonify({'success': True, 'message': 'Question supprimee'})

@app.route('/api/scores', methods=['POST'])
def save_score():
    data = request.get_json()
    
    if not data or 'name' not in data or 'score' not in data or 'total' not in data:
        return jsonify({'error': 'Missing required fields'}), 400
    
    scores = load_scores()
    
    new_score = {
        'name': data['name'][:20],
        'score': data['score'],
        'total': data['total'],
        'percentage': round((data['score'] / data['total']) * 100, 1) if data['total'] > 0 else 0,
        'category': data.get('category', 'Toutes'),
        'date': datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    
    scores.append(new_score)
    scores.sort(key=lambda x: x['percentage'], reverse=True)
    scores = scores[:10]
    
    save_scores(scores)
    
    return jsonify({'success': True, 'rank': scores.index(new_score) + 1 if new_score in scores else None})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
