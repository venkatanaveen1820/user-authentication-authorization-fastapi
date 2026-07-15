from sqlalchemy.orm import Session

from app import models, schemas


def create_task(
    db: Session,
    task: schemas.TaskCreate,
    user_id: int
):
    new_task = models.Task(
        title=task.title,
        description=task.description,
        status=task.status,
        user_id=user_id
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task

def get_tasks(db: Session, user_id: int):
    return db.query(models.Task).filter(
        models.Task.user_id == user_id
    ).all()

def get_task_by_id(db: Session, task_id: int, user_id: int):
    return db.query(models.Task).filter(
        models.Task.id == task_id,
        models.Task.user_id == user_id
    ).first()

def update_task(
    db: Session,
    task_id: int,
    user_id: int,
    task_data: schemas.TaskUpdate
):
    task = db.query(models.Task).filter(
        models.Task.id == task_id,
        models.Task.user_id == user_id
    ).first()

    if task is None:
        return None

    update_data = task_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(task, key, value)

    db.commit()
    db.refresh(task)

    return task

def delete_task(db: Session, task_id: int, user_id: int):
    task = db.query(models.Task).filter(
        models.Task.id == task_id,
        models.Task.user_id == user_id
    ).first()

    if task is None:
        return False

    db.delete(task)
    db.commit()

    return True