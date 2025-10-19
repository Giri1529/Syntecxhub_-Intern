#!/usr/bin/env python3
import json
import os
from datetime import datetime

TASKS_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("⚠️  Error reading tasks file. Starting fresh.")
        return []
    except Exception as e:
        print(f"⚠️  Error loading tasks: {e}")
        return []

def save_tasks(tasks):
    try:
        with open(TASKS_FILE, 'w') as f:
            json.dump(tasks, f, indent=2)
        return True
    except Exception as e:
        print(f"❌ Error saving tasks: {e}")
        return False

def add_task(tasks):
    print("\n" + "="*50)
    print("ADD NEW TASK")
    print("="*50)
    title = input("Task title: ").strip()
    if not title:
        print("❌ Task title cannot be empty!")
        return
    due_date = input("Due date (YYYY-MM-DD) [optional]: ").strip()
    tags = input("Tags (comma-separated) [optional]: ").strip()
    task = {
        'id': len(tasks) + 1,
        'title': title,
        'done': False,
        'created': datetime.now().strftime("%Y-%m-%d %H:%M"),
        'due_date': due_date if due_date else None,
        'tags': [tag.strip() for tag in tags.split(',')] if tags else []
    }
    tasks.append(task)
    if save_tasks(tasks):
        print(f"✅ Task added successfully! (ID: {task['id']})")

def view_tasks(tasks):
    print("\n" + "="*50)
    print("YOUR TASKS")
    print("="*50)
    if not tasks:
        print("No tasks found. Add some tasks to get started!")
        return
    for task in tasks:
        status = "✓" if task['done'] else "○"
        title = task['title']
        task_id = task['id']
        print(f"\n[{status}] {task_id}. {title}")
        if task.get('due_date'):
            print(f"    📅 Due: {task['due_date']}")
        if task.get('tags'):
            print(f"    🏷️  Tags: {', '.join(task['tags'])}")
        print(f"    📝 Created: {task['created']}")

def mark_done(tasks):
    if not tasks:
        print("❌ No tasks to mark as done!")
        return
    try:
        task_id = int(input("\nEnter task ID to mark as done: ").strip())
        for task in tasks:
            if task['id'] == task_id:
                if task['done']:
                    print("⚠️  Task already marked as done!")
                else:
                    task['done'] = True
                    if save_tasks(tasks):
                        print(f"✅ Task {task_id} marked as done!")
                return
        print(f"❌ Task with ID {task_id} not found!")
    except ValueError:
        print("❌ Invalid input! Please enter a valid task ID.")

def delete_task(tasks):
    if not tasks:
        print("❌ No tasks to delete!")
        return
    try:
        task_id = int(input("\nEnter task ID to delete: ").strip())
        for i, task in enumerate(tasks):
            if task['id'] == task_id:
                confirm = input(f"Delete '{task['title']}'? (y/n): ").strip().lower()
                if confirm in ['y', 'yes']:
                    tasks.pop(i)
                    if save_tasks(tasks):
                        print(f"✅ Task {task_id} deleted successfully!")
                else:
                    print("❌ Deletion cancelled.")
                return
        print(f"❌ Task with ID {task_id} not found!")
    except ValueError:
        print("❌ Invalid input! Please enter a valid task ID.")

def filter_by_tag(tasks):
    if not tasks:
        print("❌ No tasks available!")
        return
    tag = input("\nEnter tag to filter by: ").strip().lower()
    filtered = [t for t in tasks if tag in [tg.lower() for tg in t.get('tags', [])]]
    if not filtered:
        print(f"❌ No tasks found with tag '{tag}'")
        return
    print(f"\n{'='*50}")
    print(f"TASKS WITH TAG: {tag}")
    print("="*50)
    for task in filtered:
        status = "✓" if task['done'] else "○"
        print(f"[{status}] {task['id']}. {task['title']}")

def display_menu():
    print("\n" + "="*50)
    print("        TO-DO LIST MANAGER")
    print("="*50)
    print("\n1. Add Task")
    print("2. View All Tasks")
    print("3. Mark Task as Done")
    print("4. Delete Task")
    print("5. Filter by Tag")
    print("6. Exit")
    print("="*50)

def main():
    tasks = load_tasks()
    print(f"\nLoaded {len(tasks)} task(s) from file.")
    while True:
        display_menu()
        choice = input("\nEnter choice (1-6): ").strip()
        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            mark_done(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            filter_by_tag(tasks)
        elif choice == '6':
            print("\n✅ Tasks saved. Goodbye!")
            break
        else:
            print("❌ Invalid choice! Please enter 1-6.")

if __name__ == "__main__":
    main()