from django.shortcuts import render, redirect

QUESTIONS = [
    {
        'q': 'Python is a?',
        'o': ['Snake', 'Language', 'OS', 'Game'],
        'a': 'Language'
    },
    {
        'q': 'Django is a?',
        'o': ['Framework', 'Browser', 'DB', 'Server'],
        'a': 'Framework'
    },
    {
        'q': 'Which symbol is used for comments in Python?',
        'o': ['//', '#', '/* */', '<!-- -->'],
        'a': '#'
    },
    {
        'q': 'Which data type is immutable?',
        'o': ['List', 'Dictionary', 'Tuple', 'Set'],
        'a': 'Tuple'
    },
    {
        'q': 'Which keyword is used to define a function in Python?',
        'o': ['function', 'define', 'def', 'fun'],
        'a': 'def'
    },
    {
        'q': 'HTML stands for?',
        'o': [
            'Hyper Text Markup Language',
            'High Text Machine Language',
            'Hyperlinks and Text Markup Language',
            'Home Tool Markup Language'
        ],
        'a': 'Hyper Text Markup Language'
    },
    {
        'q': 'Which tag is used for the largest heading in HTML?',
        'o': ['<h6>', '<h4>', '<h2>', '<h1>'],
        'a': '<h1>'
    },
    {
        'q': 'CSS is used for?',
        'o': ['Structure', 'Styling', 'Database', 'Logic'],
        'a': 'Styling'
    },
    {
        'q': 'Which HTTP method is used to submit form data?',
        'o': ['GET', 'POST', 'PUT', 'DELETE'],
        'a': 'POST'
    },
    {
        'q': 'Which file manages URLs in Django?',
        'o': ['views.py', 'models.py', 'urls.py', 'admin.py'],
        'a': 'urls.py'
    }
]

def home(request):
    return render(request, 'home.html')

def quiz(request):
    if request.method == 'POST':
        score = 0
        for i, q in enumerate(QUESTIONS):
            if request.POST.get(f'q{i}') == q['a']:
                score += 1

        request.session['score'] = score
        request.session['total'] = len(QUESTIONS)
        return redirect('result')

    return render(request, 'quiz.html', {'questions': QUESTIONS})

def result(request):
    return render(
        request,
        'result.html',
        {
            'score': request.session.get('score', 0),
            'total': request.session.get('total', 0)
        }
    )
