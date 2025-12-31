from flask import render_template
from . import admin

@admin.route("/")
def menu_admin():
    return 'Admin'