def complete_task(task, user):
    from trelloapp.services.points import add_points, update_mission_progress
    task.status = "completed"
    task.save(update_fields=["status"])

    achievements = add_points(user, 10, f"Tarea completada: {task.title}")

    mission_achievements = update_mission_progress(user, task)
    achievements.extend(mission_achievements)

    return achievements
