from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from models.name_model import NameModel

name_routes = Blueprint('name_routes', __name__)
name_model = NameModel()

@name_routes.route('/')
def index():
    """Display all names"""
    try:
        search_term = request.args.get('search', '')
        if search_term:
            names = name_model.search_names(search_term)
        else:
            names = name_model.get_all_names()
        return render_template('index.html', names=names, search_term=search_term)
    except Exception as e:
        print(f"Error in index route: {str(e)}")  # Debug print
        flash(f'Error loading names: {str(e)}', 'error')
        return render_template('index.html', names=[], search_term='')

@name_routes.route('/add', methods=['GET', 'POST'])
def add_name():
    """Add a new name"""
    if request.method == 'GET':
        return render_template('add.html')
    
    try:
        name_data = {'name': request.form.get('name', '').strip()}
        
        if not name_data['name']:
            flash('Name is required', 'error')
            return render_template('add.html')
        
        name_model.create_name(name_data)
        flash(f'Name "{name_data["name"]}" added successfully!', 'success')
        return redirect(url_for('name_routes.index'))
        
    except ValueError as e:
        flash(str(e), 'error')
        return render_template('add.html')
    except Exception as e:
        flash(f'Error adding name: {str(e)}', 'error')
        return render_template('add.html')

@name_routes.route('/edit/<name_id>', methods=['GET', 'POST'])
def edit_name(name_id):
    """Edit an existing name"""
    if request.method == 'GET':
        try:
            name_entry = name_model.get_name_by_id(name_id)
            if not name_entry:
                flash('Name not found', 'error')
                return redirect(url_for('name_routes.index'))
            return render_template('edit.html', name_entry=name_entry)
        except Exception as e:
            flash(f'Error loading name: {str(e)}', 'error')
            return redirect(url_for('name_routes.index'))
    
    try:
        name_data = {'name': request.form.get('name', '').strip()}
        
        if not name_data['name']:
            flash('Name is required', 'error')
            name_entry = name_model.get_name_by_id(name_id)
            return render_template('edit.html', name_entry=name_entry)
        
        name_model.update_name(name_id, name_data)
        flash(f'Name updated to "{name_data["name"]}" successfully!', 'success')
        return redirect(url_for('name_routes.index'))
        
    except ValueError as e:
        flash(str(e), 'error')
        return redirect(url_for('name_routes.index'))
    except Exception as e:
        flash(f'Error updating name: {str(e)}', 'error')
        return redirect(url_for('name_routes.index'))

@name_routes.route('/delete/<name_id>', methods=['POST'])
def delete_name(name_id):
    """Delete a name"""
    try:
        name_entry = name_model.get_name_by_id(name_id)
        if not name_entry:
            flash('Name not found', 'error')
            return redirect(url_for('name_routes.index'))
        
        name_model.delete_name(name_id)
        flash(f'Name "{name_entry["name"]}" deleted successfully!', 'success')
        
    except ValueError as e:
        flash(str(e), 'error')
    except Exception as e:
        flash(f'Error deleting name: {str(e)}', 'error')
    
    return redirect(url_for('name_routes.index'))

# API Routes for JSON responses
@name_routes.route('/api/names', methods=['GET'])
def api_get_names():
    """API endpoint to get all names"""
    try:
        search_term = request.args.get('search', '')
        if search_term:
            names = name_model.search_names(search_term)
        else:
            names = name_model.get_all_names()
        return jsonify({'success': True, 'data': names})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@name_routes.route('/api/names', methods=['POST'])
def api_create_name():
    """API endpoint to create a name"""
    try:
        data = request.get_json()
        if not data or not data.get('name'):
            return jsonify({'success': False, 'error': 'Name is required'}), 400
        
        result = name_model.create_name(data)
        return jsonify({'success': True, 'data': result}), 201
        
    except ValueError as e:
        return jsonify({'success': False, 'error': str(e)}), 400
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@name_routes.route('/api/names/<name_id>', methods=['PUT'])
def api_update_name(name_id):
    """API endpoint to update a name"""
    try:
        data = request.get_json()
        if not data or not data.get('name'):
            return jsonify({'success': False, 'error': 'Name is required'}), 400
        
        result = name_model.update_name(name_id, data)
        return jsonify({'success': True, 'data': result})
        
    except ValueError as e:
        return jsonify({'success': False, 'error': str(e)}), 404
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@name_routes.route('/api/names/<name_id>', methods=['DELETE'])
def api_delete_name(name_id):
    """API endpoint to delete a name"""
    try:
        name_model.delete_name(name_id)
        return jsonify({'success': True, 'message': 'Name deleted successfully'})
        
    except ValueError as e:
        return jsonify({'success': False, 'error': str(e)}), 404
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500
