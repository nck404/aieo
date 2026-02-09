from flask import Blueprint, request, jsonify
from models import db, User, UserAssessment
from flask_jwt_extended import jwt_required, get_jwt_identity

assessment_bp = Blueprint('assessment', __name__)

def generate_evaluation(scores, target_score, study_time):
    avg_score = sum(scores.values()) / 4
    weakest_skill = min(scores, key=scores.get)
    
    evaluation = ""
    
    # Generic level assessment
    if avg_score < 4.0:
        evaluation += "Bạn đang ở giai đoạn khởi động. Hãy tập trung xây dựng nền tảng từ vựng và ngữ pháp vững chắc. "
    elif avg_score < 6.0:
        evaluation += "Bạn đã có nền tảng khá tốt. Giai đoạn này cần tập trung vào kỹ năng làm bài và mở rộng vốn từ chuyên sâu. "
    else:
        evaluation += "Trình độ của bạn rất tốt! Hãy luyện tập cường độ cao với các đề thi thật để tối ưu hóa điểm số. "
        
    # Weakest skill advice
    skill_advice = {
        "speaking": "Đặc biệt, hãy luyện nói hàng ngày để tăng phản xạ tự nhiên.",
        "reading": "Hãy đọc thêm các bài báo khoa học để cải thiện tốc độ đọc hiểu.",
        "listening": "Nghe podcast tiếng Anh mỗi ngày sẽ giúp bạn quen với nhiều accent khác nhau.",
        "writing": "Thực hành viết essay định kỳ và nhờ người có kinh nghiệm sửa bài."
    }
    evaluation += skill_advice.get(weakest_skill, "")
    
    # Study time advice
    if study_time < 2:
        evaluation += " Với thời gian học hiện tại, bạn cần tận dụng tối đa sự tập trung."
    elif study_time > 4:
        evaluation += " Sự chăm chỉ của bạn chắc chắn sẽ được đền đáp xứng đáng!"
        
    return evaluation

@assessment_bp.route('/submit', methods=['POST'])
@jwt_required()
def submit_assessment():
    current_user_id = get_jwt_identity()
    user = User.query.get(current_user_id)
    if not user:
        return jsonify({"msg": "User not found"}), 404
        
    data = request.get_json()
    
    # Extract data
    has_taken_exam = data.get('has_taken_exam', False)
    exam_center = data.get('exam_center', '')
    scores = {
        'speaking': float(data.get('speaking_score', 0)),
        'reading': float(data.get('reading_score', 0)),
        'listening': float(data.get('listening_score', 0)),
        'writing': float(data.get('writing_score', 0))
    }
    target_score = float(data.get('target_score', 0))
    study_time = float(data.get('study_time_daily', 0))
    
    # Generate evaluation
    evaluation_text = generate_evaluation(scores, target_score, study_time)
    
    # Check if assessment exists
    assessment = UserAssessment.query.filter_by(user_id=user.id).first()
    if not assessment:
        assessment = UserAssessment(user_id=user.id)
        
    # Update fields
    assessment.has_taken_exam = has_taken_exam
    assessment.exam_center = exam_center
    assessment.speaking_score = scores['speaking']
    assessment.reading_score = scores['reading']
    assessment.listening_score = scores['listening']
    assessment.writing_score = scores['writing']
    assessment.target_score = target_score
    assessment.study_time_daily = study_time
    assessment.evaluation_text = evaluation_text
    
    db.session.add(assessment)
    db.session.commit()
    
    return jsonify({
        "msg": "Assessment saved",
        "evaluation": evaluation_text,
        "redirect": "/user"  # Frontend can use this to redirect
    }), 200

@assessment_bp.route('/me', methods=['GET'])
@jwt_required()
def get_assessment():
    current_user_id = get_jwt_identity()
    assessment = UserAssessment.query.filter_by(user_id=current_user_id).first()
    
    if assessment:
        return jsonify(assessment.to_dict()), 200
    else:
        return jsonify({"msg": "No assessment found"}), 404
