import os

pages_dir = r"c:\Users\taksh\Documents\Patelstock\frontend\pages"
for f in os.listdir(pages_dir):
    if f.endswith('.html'):
        path = os.path.join(pages_dir, f)
        with open(path, 'r', encoding='utf-8') as file:
            content = file.read()
        
        changed = False
        target = '<td><div style="display:flex;gap:8px">'
        replacement = '<td class="actions"><div style="display:flex;gap:8px">'
        
        target2 = '<td>\n        <div style="display:flex;gap:8px">'
        replacement2 = '<td class="actions">\n        <div style="display:flex;gap:8px">'
        
        if target in content:
            content = content.replace(target, replacement)
            changed = True
            
        if target2 in content:
            content = content.replace(target2, replacement2)
            changed = True
        
        if changed:
            with open(path, 'w', encoding='utf-8') as file:
                file.write(content)
            print(f'Updated {f}')
