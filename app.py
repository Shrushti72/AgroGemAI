from flask import Flask, render_template

app = Flask(__name__)

# Portfolio data
portfolio_data = {
    'name': 'Shrushti Wakchaure',
    'title': 'AI/ML Engineer & Python Developer',
    'bio': 'Passionate about building intelligent systems that solve real-world problems. Specializing in AI/ML, Data Science, and Climate Tech solutions.',
    'github': 'https://github.com/Shrushti72',
    'linkedin': 'https://www.linkedin.com/in/shrushti-wakchaure/',
    'email': 'shrushti.wakchaure@example.com',
    
    'skills': [
        {'name': 'Artificial Intelligence & Machine Learning', 'icon': '🤖'},
        {'name': 'Python Development', 'icon': '🐍'},
        {'name': 'Data Science & Analytics', 'icon': '📊'},
        {'name': 'API Integration (OpenAI, Gemini)', 'icon': '🔌'},
        {'name': 'Cloud Services (Firebase)', 'icon': '☁️'},
        {'name': 'Web Frameworks (Flask, Streamlit)', 'icon': '🌐'},
        {'name': 'Natural Language Processing', 'icon': '💬'},
        {'name': 'Predictive Analytics', 'icon': '📈'}
    ],
    
    'projects': [
        {
            'title': 'AgroGemAI',
            'description': 'AI-powered Smart Farming Assistant using Streamlit, Gemini API, and Firebase Firestore. Helps farmers make data-driven decisions for better crop management.',
            'tech': ['Python', 'Streamlit', 'Gemini API', 'Firebase'],
            'github': 'https://github.com/Shrushti72/AgroGemAI',
            'featured': True
        },
        {
            'title': 'AI Predictive Maintenance',
            'description': 'AI-powered predictive maintenance dashboard with real-time sensor simulation, anomaly detection, and RUL (Remaining Useful Life) prediction.',
            'tech': ['Python', 'Machine Learning', 'Anomaly Detection', 'Dashboard'],
            'github': 'https://github.com/Shrushti72/AI-Predictive-Maintenance',
            'featured': True
        },
        {
            'title': 'Climate Assistant',
            'description': 'A command-line climate sustainability assistant using RAG, emissions calculator, and weather API to promote environmental awareness.',
            'tech': ['Python', 'RAG', 'Weather API', 'CLI'],
            'github': 'https://github.com/Shrushti72/Climate_Assistant',
            'featured': True
        },
        {
            'title': 'Weather Dashboard',
            'description': 'Interactive weather dashboard providing real-time weather data and forecasts with beautiful visualizations.',
            'tech': ['Python', 'Data Visualization', 'API Integration'],
            'github': 'https://github.com/Shrushti72/weather-dashboard',
            'featured': False
        },
        {
            'title': 'Langflow Support Ticket System',
            'description': 'Complete Langflow project that processes support tickets using OpenAI, classifies sentiment, calculates metrics, and sends formatted email reports.',
            'tech': ['Python', 'Langflow', 'OpenAI', 'NLP'],
            'github': 'https://github.com/Shrushti72/langflow_Julycompetition',
            'featured': True
        },
        {
            'title': 'Langchain OpenAI Integration',
            'description': 'Advanced integration project leveraging Langchain and OpenAI for building intelligent conversational applications.',
            'tech': ['Python', 'Langchain', 'OpenAI', 'LLM'],
            'github': 'https://github.com/Shrushti72/Langchain_OpenAI',
            'featured': False
        }
    ]
}

@app.route('/')
def index():
    return render_template('index.html', data=portfolio_data)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
