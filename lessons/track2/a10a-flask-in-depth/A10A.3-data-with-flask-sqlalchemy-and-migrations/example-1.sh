# In the folder that holds the notes package, with flask-migrate installed:
flask --app notes db init
flask --app notes db migrate -m "create notes"
flask --app notes db upgrade

# Now add this line to Note in notes/models.py (and import false from sqlalchemy):
#     pinned: Mapped[bool] = mapped_column(default=False, server_default=false())
flask --app notes db migrate -m "add pinned"
flask --app notes db upgrade
flask --app notes db history
