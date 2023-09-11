import json
data = {'name': input('Name: '), 'age': int(input('Age: '))}
with open('data.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print('Saved to data.json')
