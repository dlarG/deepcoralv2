from extensions import db
from datetime import datetime

class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    firstname = db.Column(db.String(100), nullable=False)
    middlename = db.Column(db.String(100), nullable=True)
    lastname = db.Column(db.String(100), nullable=False)
    gender = db.Column(db.String(10), nullable=True)
    contact_number = db.Column(db.String(20), nullable=True)
    birthdate = db.Column(db.Date, nullable=True)
    profile_image = db.Column(db.Text, nullable=True)
    bio = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(50), nullable=True)
    roletype = db.Column(db.Enum('admin', 'biologist', 'guest', name="role_types"), nullable=False, default="guest")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, nullable=True)
    deleted_at = db.Column(db.DateTime, nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "firstname": self.firstname,
            "middlename": self.middlename,
            "lastname": self.lastname,
            "gender": self.gender,
            "contact_number": self.contact_number,
            "birthdate": str(self.birthdate) if self.birthdate else None,
            "profile_image": self.profile_image,
            "bio": self.bio,
            "status": self.status,
            "roletype": self.roletype,
            "created_at": str(self.created_at),
            "updated_at": str(self.updated_at) if self.updated_at else None,
            "deleted_at": str(self.deleted_at) if self.deleted_at else None,
        }
