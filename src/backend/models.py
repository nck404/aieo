from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128))
    last_login_ip = db.Column(db.String(45))
    avatar_url = db.Column(db.String(255), nullable=True)
    username_last_updated = db.Column(db.DateTime, nullable=True)
    
    bio = db.Column(db.Text, nullable=True)
    job_title = db.Column(db.String(100), nullable=True)
    links = db.Column(db.JSON, nullable=True)
    is_admin = db.Column(db.Boolean, default=False)
    
    # Relationship to user assessment
    assessment = db.relationship('UserAssessment', backref='user', uselist=False, lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "last_login_ip": self.last_login_ip,
            "avatar_url": self.avatar_url,
            "username_last_updated": self.username_last_updated.isoformat() if self.username_last_updated else None,
            "bio": self.bio,
            "job_title": self.job_title,
            "links": self.links,
            "is_admin": self.is_admin,
            "has_assessment": self.assessment is not None
        }

class UserAssessment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False, unique=True)
    has_taken_exam = db.Column(db.Boolean, default=False)
    exam_center = db.Column(db.String(100), nullable=True)
    speaking_score = db.Column(db.Float, nullable=True)
    reading_score = db.Column(db.Float, nullable=True)
    listening_score = db.Column(db.Float, nullable=True)
    writing_score = db.Column(db.Float, nullable=True)
    target_score = db.Column(db.Float, nullable=True)
    study_time_daily = db.Column(db.Float, nullable=True) # Hours
    evaluation_text = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    def to_dict(self):
        return {
            "has_taken_exam": self.has_taken_exam,
            "exam_center": self.exam_center,
            "scores": {
                "speaking": self.speaking_score,
                "reading": self.reading_score,
                "listening": self.listening_score,
                "writing": self.writing_score
            },
            "target_score": self.target_score,
            "study_time_daily": self.study_time_daily,
            "evaluation_text": self.evaluation_text,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }

class VocabularyFolder(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    color = db.Column(db.String(7), default='#3b82f6')
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    user = db.relationship('User', backref=db.backref('folders', lazy=True))

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "color": self.color
        }

class VocabularyWord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    folder_id = db.Column(db.Integer, db.ForeignKey('vocabulary_folder.id'), nullable=True)
    word = db.Column(db.String(150), nullable=False)
    definition = db.Column(db.Text, nullable=True)
    notes = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    user = db.relationship('User', backref=db.backref('words', lazy=True))
    folder = db.relationship('VocabularyFolder', backref=db.backref('words', lazy=True))

    def to_dict(self):
        return {
            "id": self.id,
            "folderId": self.folder_id,
            "word": self.word,
            "definition": self.definition,
            "notes": self.notes
        }
class ReadingTest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=True)
    content = db.Column(db.Text, nullable=False)  # The passage
    category = db.Column(db.String(100), nullable=True)
    type = db.Column(db.String(100), nullable=True)  # Main question type
    topic = db.Column(db.String(100), nullable=True)
    difficulty = db.Column(db.String(50), nullable=True)
    time_limit = db.Column(db.Integer, default=20)  # in minutes
    questions = db.Column(db.JSON, nullable=False)  # Structured JSON for questions
    image_url = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "content": self.content,
            "category": self.category,
            "type": self.type,
            "topic": self.topic,
            "difficulty": self.difficulty,
            "time_limit": self.time_limit,
            "questions": self.questions,
            "image_url": self.image_url,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }

class ListeningTest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=True)
    audio_url = db.Column(db.String(255), nullable=False)
    category = db.Column(db.String(100), nullable=True)
    type = db.Column(db.String(100), nullable=True)
    topic = db.Column(db.String(100), nullable=True)
    difficulty = db.Column(db.String(50), nullable=True)
    time_limit = db.Column(db.Integer, default=30)
    questions = db.Column(db.JSON, nullable=False)
    image_url = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "audio_url": self.audio_url,
            "category": self.category,
            "type": self.type,
            "topic": self.topic,
            "difficulty": self.difficulty,
            "time_limit": self.time_limit,
            "questions": self.questions,
            "image_url": self.image_url,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }
