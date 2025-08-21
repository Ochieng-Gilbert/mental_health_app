# 📘 API Endpoint List

## ✅ Authentication
| Method | Endpoint            | Description            |
|--------|---------------------|------------------------|
| POST   | /register           | Register a new user    |
| POST   | /login              | Log in a user          |

## 🧠 Emotion Logging
| Method | Endpoint            | Description                    |
|--------|---------------------|--------------------------------|
| POST   | /log_emotion        | Log an emotion                 |
| GET    | /emotions           | Get all emotions for a user    |

## 💡 Recommendations
| Method | Endpoint                    | Description                         |
|--------|-----------------------------|-------------------------------------|
| GET    | /recommendations            | Get all available recommendations   |
| GET    | /user_recommendations       | Get user-specific recommendations   |

## 💬 Chat Sessions
| Method | Endpoint            | Description                          |
|--------|---------------------|--------------------------------------|
| POST   | /chat               | Start or continue a chat session     |
| GET    | /chat/<session_id>  | Get all messages from a chat session |

## 📚 Resources
| Method | Endpoint            | Description                        |
|--------|---------------------|------------------------------------|
| GET    | /resources          | Get all therapy resources          |

## 📅 Mood Journal
| Method | Endpoint            | Description                     |
|--------|---------------------|---------------------------------|
| POST   | /journal            | Add a journal entry             |
| GET    | /journal            | Get all journal entries         |

## ✅ Daily Check-in
| Method | Endpoint            | Description                        |
|--------|---------------------|------------------------------------|
| POST   | /checkin            | Submit daily check-in              |
| GET    | /checkin            | View daily check-in logs           |

## 📣 Notifications
| Method | Endpoint            | Description                     |
|--------|---------------------|---------------------------------|
| GET    | /notifications      | Get user notifications          |

## ⭐ Feedback
| Method | Endpoint            | Description                     |
|--------|---------------------|---------------------------------|
| POST   | /feedback           | Submit user feedback            |
