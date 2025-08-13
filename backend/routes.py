from . import app
import os
import json
from flask import jsonify, request, make_response, abort, url_for, redirect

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
    return jsonify(data), 200

######################################################################
# GET A PICTURE
######################################################################


@app.route("/picture/<int:id>", methods=["GET"])
def get_picture_by_id(id):
    if not data:
        return {"message": "Internal server error"}, 500
    for item in data:
        if id ==  item['id']:
            return jsonify(item), 200
    return {"message": "Not found"}, 404


######################################################################
# CREATE A PICTURE
######################################################################
@app.route("/picture", methods=["POST"])
def create_picture():
    obj = request.json
    if not obj:
        return {"message": "Internal server error"}, 500

    for existing in data:
        if existing['id'] == obj['id']:
            return {"Message": f"picture with id {existing['id']} already present"}, 302
    data.append(obj)
    return jsonify(obj), 201

######################################################################
# UPDATE A PICTURE
######################################################################


@app.route("/picture/<int:id>", methods=["PUT"])
def update_picture(id):
    obj = request.json
    for idx in range(len(data)):
        item = data[idx]
        if id == item['id']:
            data[idx] = obj
            return {"message": "Update successed"}, 200
    return {"message": "Internal server error"}, 500 

######################################################################
# DELETE A PICTURE
######################################################################
@app.route("/picture/<int:id>", methods=["DELETE"])
def delete_picture(id):
    found = None
    for idx in range(len(data)):
        item = data[idx]
        if id == item['id']:
            found = idx
    if found is None:
        return {"message": "Not Found"}, 404 
    data.pop(idx)
    return {}, 204 
