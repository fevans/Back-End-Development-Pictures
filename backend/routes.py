from . import app
import os
import json
from flask import jsonify, request, make_response, abort, url_for  # noqa; F401

SITE_ROOT = os.path.realpath(os.path.dirname(__file__))
json_url = os.path.join(SITE_ROOT, "data", "pictures.json")
data: list = json.load(open(json_url))

######################################################################
# RETURN HEALTH OF THE APP
######################################################################


@app.route("/health")
def health():
    return jsonify(dict(status="OK")), 200

######################################################################
# COUNT THE NUMBER OF PICTURES
######################################################################


@app.route("/count")
def count():
    """return length of data"""
    if data:
        return jsonify(length=len(data)), 200

    return {"message": "Internal server error"}, 500


######################################################################
# GET ALL PICTURES
######################################################################
@app.route("/picture", methods=["GET"])
def get_pictures():
    urls = [picture["pic_url"] for picture in data]
    return jsonify(urls), 200

######################################################################
# GET A PICTURE
######################################################################


@app.route("/picture/<int:id>", methods=["GET"])
def get_picture_by_id(id):
    res = [picture for picture in data if picture["id"] == id]
    if res:
        return jsonify(res[0]), 200
    return {"message": "picture not found"}, 404
    


######################################################################
# CREATE A PICTURE
######################################################################
@app.route("/picture", methods=["POST"])
def create_picture():
    new_picture = request.get_json()
    # Check if the JSON data is empty or None
    if not new_picture:
        # Return a JSON response indicating that the request data is invalid
        # with a status code of 422 (Unprocessable Entity)
        return {"message": "Invalid input, no data provided"}, 422
    # Proceed with further processing of 'new_person', such as adding it to a database
    idcheck = [picture["id"] for picture in data if picture["id"] == new_picture["id"] ]
    if idcheck:
        return jsonify({"Message": f"picture with id {new_picture['id']} already present"}), 302
    # or validating its contents before saving it
    data.append(new_picture)
    # Assuming the processing is successful, return a success message with status code 201 (Created)
    return jsonify(new_picture), 201

######################################################################
# UPDATE A PICTURE
######################################################################


@app.route("/picture/<int:id>", methods=["PUT"])
def update_picture(id):
    new_picture = request.get_json()
    # Check if the JSON data is empty or None
    if not new_picture:
        # Return a JSON response indicating that the request data is invalid
        # with a status code of 422 (Unprocessable Entity)
        return {"message": "Invalid input, no data provided"}, 422
    # Proceed with further processing of 'new_person', such as adding it to a database
    idcheck = [picture for picture in data if picture["id"] == id ]
    if not idcheck:
        return jsonify({"Message": f"picture not found"}), 404
    # or validating its contents before saving it
    for idx, item in enumerate(data):
        if item["id"] == id:
            item = new_picture
            data[idx] = item
    

    # Assuming the processing is successful, return a success message with status code 201 (Created)
    return jsonify(new_picture), 200

######################################################################
# DELETE A PICTURE
######################################################################
@app.route("/picture/<int:id>", methods=["DELETE"])
def delete_picture(id):
    res = [picture for picture in data if picture["id"] == id]
    if res:
        data.remove(res[0])
        return {"message": f"picture with ID '{id}' deleted"}, 204
    return {"message": "picture not found"}, 404
