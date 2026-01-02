from flask import Blueprint

api = Blueprint(
    'api',
    __name__,
    static_folder='static',
    template_folder='template',
    url_prefix='/api'
)