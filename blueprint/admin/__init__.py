from flask import Blueprint

admin = Blueprint(
    'admin',
    __name__,
    template_folder='template',
    static_folder='static',
    url_prefix='/admin'
    
    )

from . import routes