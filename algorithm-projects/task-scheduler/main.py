import random

from scheduler import TaskScheduler


def main():
    random.seed(7)
    scheduler = TaskScheduler()
    for i in range(1, 21):
        scheduler.insert(f"task-{i:02}", random.randint(1, 10))

    order = 1
    while len(scheduler):
        task = scheduler.extract_max()
        print(f"{order:2}. {task.name}  priority={task.priority}")
        scheduler.age(limit=15)
        order += 1


if __name__ == "__main__":
    main()
