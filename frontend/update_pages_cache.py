import os
import re

pages_dir = r"c:\Users\taksh\Documents\Patelstock\frontend\pages"
critical_style = """  <style>
    .sidebar{position:fixed!important;top:0;left:0;width:256px!important;height:100vh!important;background:#0f172a!important;z-index:200!important;display:flex!important;flex-direction:column!important;overflow:hidden;}
    .main-content{margin-left:256px!important;min-height:100vh!important;background:#f1f5f9!important;}
    .topbar{height:60px!important;background:#fff!important;border-bottom:1px solid #e2e8f0!important;display:flex!important;align-items:center!important;padding:0 28px!important;position:sticky!important;top:0!important;z-index:100!important;}
    .page-content{padding:28px!important;}
    @media(max-width:900px){.sidebar{transform:translateX(-100%);transition:transform .22s ease;}.sidebar.open{transform:translateX(0)!important;}.main-content{margin-left:0!important;}.mobile-toggle{display:flex!important;}}
  </style>"""

for filename in os.listdir(pages_dir):
    if filename.endswith(".html"):
        filepath = os.path.join(pages_dir, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Add cache bust
        content = re.sub(r'href="\.\./css/style\.css(\?v=\d+)?"', r'href="../css/style.css?v=3"', content)
        content = re.sub(r'src="\.\./js/api\.js(\?v=\d+)?"', r'src="../js/api.js?v=3"', content)
        content = re.sub(r'src="\.\./js/sidebar\.js(\?v=\d+)?"', r'src="../js/sidebar.js?v=3"', content)
        
        # Inject style before </head> if not exists
        if '.sidebar{position:fixed!important' not in content:
            content = content.replace("</head>", f"{critical_style}\n</head>")
            
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {filename}")
