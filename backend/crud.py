from sqlalchemy.orm import Session
import models, schemas

def get_templates(db: Session, skip: int = 0, limit: int = 100):
    """
    Retrieve all template records from the database.
    """
    return db.query(models.Template).offset(skip).limit(limit).all()

def get_active_templates(db: Session):
    """
    Retrieve all templates marked as active from the database.
    """
    return db.query(models.Template).filter(models.Template.is_active == True).all()

def create_template(db: Session, template: schemas.Template):
    """
    Create a new template record in the database.
    """
    db_template = models.Template(
        id=template.id,
        name=template.name,
        query_string=template.query_string,
        engine_filters=template.engine_filters,
        is_active=template.is_active,
        prompt_instruction=template.prompt_instruction
    )
    db.add(db_template)
    db.commit()
    db.refresh(db_template)
    return db_template

