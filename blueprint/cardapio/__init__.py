from flask import Blueprint

cardapio = Blueprint(
    'cardapio',
    __name__,
    static_folder='static',
    template_folder='templates',
    url_prefix='/cardapio'
)