
from flask import Blueprint, request, jsonify
from flask_security import auth_required, current_user
from models import db, Note

api = Blueprint('api', __name__)

@api.route('/notes', methods=['GET'])
@auth_required('token')
def get_notes():
    search = request.args.get('search', '')

    notes = Note.query.filter(
        Note.user_id == current_user.id,
        Note.title.contains(search)
    ).all()

    return jsonify([
        {
            'id': note.id,
            'title': note.title,
            'content': note.content
        }
        for note in notes
    ])

@api.route('/notes', methods=['POST'])
@auth_required('token')
def create_note():
    data = request.json

    note = Note(
        title=data['title'],
        content=data['content'],
        user_id=current_user.id
    )

    db.session.add(note)
    db.session.commit()

    return jsonify({'message': 'Note created'})

@api.route('/notes/<int:id>', methods=['PUT'])
@auth_required('token')
def update_note(id):
    note = Note.query.get(id)

    if not note:
        return jsonify({'message': 'Note not found'}), 404

    data = request.json

    note.title = data['title']
    note.content = data['content']

    db.session.commit()

    return jsonify({'message': 'Note updated'})

@api.route('/notes/<int:id>', methods=['DELETE'])
@auth_required('token')
def delete_note(id):
    note = Note.query.get(id)

    if not note:
        return jsonify({'message': 'Note not found'}), 404

    db.session.delete(note)
    db.session.commit()

    return jsonify({'message': 'Note deleted'})
