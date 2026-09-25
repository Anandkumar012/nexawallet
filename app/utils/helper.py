from flask import jsonify
import uuid

def format_form_errors(form):

    messages = []

    for field_name, field_errors in form.errors.items():

        field_label = getattr(
            form,
            field_name
        ).label.text

        for error in field_errors:
            messages.append(
                f"{field_label}: {error}"
            )

    return "\n".join(messages)
    


def json_response(success , category , msg , url) :
	return jsonify({
		"success": success,
        "category": category,
        "message": msg,
        "redirect_url": url
	})

def generate_uuid():
    return uuid.uuid4()