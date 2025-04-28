import json
todos = []
for _ in range(3):
    todos.append({'task': input('Task: '), 'done': False})
with open('todos.json','w',encoding='utf-8') as f:
    json.dump(todos,f,ensure_ascii=False,indent=2)
print('Saved todos.json')
