{
  "language": "Python",
  "filename": "todo.py",
  "code": "import sys\n\ntodos = []\n\ndef add_task(task):\n    todos.append(task)\n\ndef view_tasks():\n    for i, task in enumerate(todos):\n        print(f"{i+1}: {task}")\n\ndef delete_task(index):\n    if 1 <= index <= len(todos):\n        del todos[index - 1]\n    else:\n        print('Invalid task index')\n\nif __name__ == '__main__':\n    if len(sys.argv) < 3:\n        print('Usage: python todo.py <add|view|delete> [task]')\n    else:\n        command = sys.argv[1]\n        if command == 'add':\n            add_task(sys.argv[2])\n        elif command == 'view':\n            view_tasks()\n        elif command == 'delete':\n            delete_task(int(sys.argv[2]))\n        else:\n            print('Invalid command')",
  "extra_files": []
}
