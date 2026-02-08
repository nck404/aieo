from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, User, ReadingTest, ListeningTest

ielts_bp = Blueprint('ielts', __name__)

def check_admin(user_id):
    user = User.query.get(user_id)
    return user and user.is_admin

# --- READING ROUTES ---

@ielts_bp.route('/reading', methods=['GET'])
def get_reading_tests():
    tests = ReadingTest.query.order_by(ReadingTest.created_at.desc()).all()
    return jsonify([t.to_dict() for t in tests])

@ielts_bp.route('/reading/<int:test_id>', methods=['GET'])
def get_reading_test(test_id):
    test = ReadingTest.query.get_or_404(test_id)
    return jsonify(test.to_dict())

@ielts_bp.route('/reading', methods=['POST'])
@jwt_required()
def create_reading_test():
    user_id = get_jwt_identity()
    if not check_admin(user_id):
        return jsonify({"msg": "Admin access required"}), 403
    
    data = request.json
    new_test = ReadingTest(
        title=data.get('title'),
        description=data.get('description'),
        content=data.get('content'),
        category=data.get('category'),
        type=data.get('type'),
        topic=data.get('topic'),
        difficulty=data.get('difficulty'),
        time_limit=data.get('timeLimit', 20),
        questions=data.get('questions'),
        image_url=data.get('imageUrl')
    )
    db.session.add(new_test)
    db.session.commit()
    return jsonify(new_test.to_dict()), 201

@ielts_bp.route('/reading/<int:test_id>', methods=['PUT'])
@jwt_required()
def update_reading_test(test_id):
    user_id = get_jwt_identity()
    if not check_admin(user_id):
        return jsonify({"msg": "Admin access required"}), 403
    
    test = ReadingTest.query.get_or_404(test_id)
    data = request.json
    
    test.title = data.get('title', test.title)
    test.description = data.get('description', test.description)
    test.content = data.get('content', test.content)
    test.category = data.get('category', test.category)
    test.type = data.get('type', test.type)
    test.topic = data.get('topic', test.topic)
    test.difficulty = data.get('difficulty', test.difficulty)
    test.time_limit = data.get('timeLimit', test.time_limit)
    test.questions = data.get('questions', test.questions)
    test.image_url = data.get('imageUrl', test.image_url)
    
    db.session.commit()
    return jsonify(test.to_dict())

@ielts_bp.route('/reading/<int:test_id>', methods=['DELETE'])
@jwt_required()
def delete_reading_test(test_id):
    user_id = get_jwt_identity()
    if not check_admin(user_id):
        return jsonify({"msg": "Admin access required"}), 403
    
    test = ReadingTest.query.get_or_404(test_id)
    db.session.delete(test)
    db.session.commit()
    return jsonify({"msg": "Test deleted"})

# --- LISTENING ROUTES ---

@ielts_bp.route('/listening', methods=['GET'])
def get_listening_tests():
    tests = ListeningTest.query.order_by(ListeningTest.created_at.desc()).all()
    return jsonify([t.to_dict() for t in tests])

@ielts_bp.route('/listening/<int:test_id>', methods=['GET'])
def get_listening_test(test_id):
    test = ListeningTest.query.get_or_404(test_id)
    return jsonify(test.to_dict())

@ielts_bp.route('/listening', methods=['POST'])
@jwt_required()
def create_listening_test():
    user_id = get_jwt_identity()
    if not check_admin(user_id):
        return jsonify({"msg": "Admin access required"}), 403
    
    data = request.json
    new_test = ListeningTest(
        title=data.get('title'),
        description=data.get('description'),
        audio_url=data.get('audioUrl'),
        category=data.get('category'),
        type=data.get('type'),
        topic=data.get('topic'),
        difficulty=data.get('difficulty'),
        time_limit=data.get('timeLimit', 30),
        questions=data.get('questions'),
        image_url=data.get('imageUrl')
    )
    db.session.add(new_test)
    db.session.commit()
    return jsonify(new_test.to_dict()), 201

@ielts_bp.route('/listening/<int:test_id>', methods=['PUT'])
@jwt_required()
def update_listening_test(test_id):
    user_id = get_jwt_identity()
    if not check_admin(user_id):
        return jsonify({"msg": "Admin access required"}), 403
    
    test = ListeningTest.query.get_or_404(test_id)
    data = request.json
    
    test.title = data.get('title', test.title)
    test.description = data.get('description', test.description)
    test.audio_url = data.get('audioUrl', test.audio_url)
    test.category = data.get('category', test.category)
    test.type = data.get('type', test.type)
    test.topic = data.get('topic', test.topic)
    test.difficulty = data.get('difficulty', test.difficulty)
    test.time_limit = data.get('timeLimit', test.time_limit)
    test.questions = data.get('questions', test.questions)
    test.image_url = data.get('imageUrl', test.image_url)
    
    db.session.commit()
    return jsonify(test.to_dict())

@ielts_bp.route('/listening/<int:test_id>', methods=['DELETE'])
@jwt_required()
def delete_listening_test(test_id):
    user_id = get_jwt_identity()
    if not check_admin(user_id):
        return jsonify({"msg": "Admin access required"}), 403
    
    test = ListeningTest.query.get_or_404(test_id)
    db.session.delete(test)
    db.session.commit()
    return jsonify({"msg": "Test deleted"})
