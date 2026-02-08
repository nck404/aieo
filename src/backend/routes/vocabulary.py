from flask import Blueprint, request, jsonify
from models import db, VocabularyFolder, VocabularyWord
from flask_jwt_extended import jwt_required, get_jwt_identity

vocab_bp = Blueprint('vocab', __name__)

@vocab_bp.route('/data', methods=['GET'])
@jwt_required()
def get_vocab_data():
    user_id = get_jwt_identity()
    folders = VocabularyFolder.query.filter_by(user_id=user_id).all()
    words = VocabularyWord.query.filter_by(user_id=user_id).all()
    
    # If user is new and has no folders, create default ones
    if not folders:
        f1 = VocabularyFolder(user_id=user_id, name='Academic', color='#3b82f6')
        f2 = VocabularyFolder(user_id=user_id, name='Daily Life', color='#10b981')
        f3 = VocabularyFolder(user_id=user_id, name='Work', color='#8b5cf6')
        db.session.add_all([f1, f2, f3])
        db.session.commit()
        folders = [f1, f2, f3]

    return jsonify({
        "folders": [f.to_dict() for f in folders],
        "words": [w.to_dict() for w in words]
    }), 200

@vocab_bp.route('/word', methods=['POST'])
@jwt_required()
def add_word():
    user_id = get_jwt_identity()
    data = request.get_json()
    if not data or not data.get('word'):
        return jsonify({"msg": "Missing word"}), 400
    
    new_word = VocabularyWord(
        user_id=user_id,
        word=data['word'],
        folder_id=data.get('folderId'),
        definition=data.get('definition', ''),
        notes=data.get('notes', '')
    )
    db.session.add(new_word)
    db.session.commit()
    return jsonify(new_word.to_dict()), 201

@vocab_bp.route('/word/<int:word_id>', methods=['PUT'])
@jwt_required()
def update_word(word_id):
    user_id = get_jwt_identity()
    word = VocabularyWord.query.filter_by(id=word_id, user_id=user_id).first_or_404()
    
    data = request.get_json()
    if 'word' in data: word.word = data['word']
    if 'definition' in data: word.definition = data['definition']
    if 'notes' in data: word.notes = data['notes']
    if 'folderId' in data: word.folder_id = data['folderId']
    
    db.session.commit()
    return jsonify(word.to_dict()), 200

@vocab_bp.route('/word/<int:word_id>', methods=['DELETE'])
@jwt_required()
def delete_word(word_id):
    user_id = get_jwt_identity()
    word = VocabularyWord.query.filter_by(id=word_id, user_id=user_id).first_or_404()
    db.session.delete(word)
    db.session.commit()
    return jsonify({"msg": "Word deleted"}), 200

@vocab_bp.route('/folder', methods=['POST'])
@jwt_required()
def add_folder():
    user_id = get_jwt_identity()
    data = request.get_json()
    if not data or not data.get('name'):
        return jsonify({"msg": "Missing name"}), 400
    
    new_folder = VocabularyFolder(
        user_id=user_id,
        name=data['name'],
        color=data.get('color', '#3b82f6')
    )
    db.session.add(new_folder)
    db.session.commit()
    return jsonify(new_folder.to_dict()), 201

@vocab_bp.route('/folder/<int:folder_id>', methods=['DELETE'])
@jwt_required()
def delete_folder(folder_id):
    user_id = get_jwt_identity()
    folder = VocabularyFolder.query.filter_by(id=folder_id, user_id=user_id).first_or_404()
    
    # Delete all words in this folder
    VocabularyWord.query.filter_by(folder_id=folder_id, user_id=user_id).delete()
    
    db.session.delete(folder)
    db.session.commit()
    return jsonify({"msg": "Folder and its words deleted"}), 200
