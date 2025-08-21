def generate_recommendations(emotion):
    recommendations = {
        "happy": [
            "Keep a gratitude journal today.",
            "Celebrate your wins, no matter how small.",
            "Spread your positivity by encouraging someone else."
        ],
        "sad": [
            "Talk to a close friend or family member.",
            "Take a short walk or do light exercise.",
            "Try journaling about your feelings."
        ],
        "angry": [
            "Take a deep breath and count to 10.",
            "Go for a walk to release tension.",
            "Write down what's bothering you and reflect on it."
        ],
        "anxious": [
            "Try a 5-minute deep breathing exercise.",
            "Focus on things you can control.",
            "Limit screen time and negative news."
        ],
        "neutral": [
            "Check in with your goals for the week.",
            "Listen to calm music or read a book.",
            "Try a short mindfulness or meditation session."
        ]
    }

    return recommendations.get(emotion.lower(), ["No specific recommendation. Just take care of yourself."])
