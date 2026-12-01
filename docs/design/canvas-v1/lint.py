import sys, pathlib, re
from html.parser import HTMLParser
VOID={'meta','link','input','br','hr','img','path','circle','rect'}
class P(HTMLParser):
    def __init__(s): super().__init__(); s.st=[]; s.err=[]
    def handle_starttag(s,t,a):
        if t not in VOID: s.st.append(t)
    def handle_startendtag(s,t,a): pass
    def handle_endtag(s,t):
        if t in VOID: return
        if s.st and s.st[-1]==t: s.st.pop()
        else: s.err.append(f"close {t} but open {s.st[-3:]}")
bad=0
for f in sorted((pathlib.Path(__import__('os').environ.get('CANVAS_OUT','/tmp/isla-canvas-v1'))/'project').glob('*.dc.html')):
    t=f.read_text(); body=t.split('<x-dc>',1)[1].split('</x-dc>',1)[0]
    p=P(); p.feed(body)
    probs=p.err[:3]+([f"unclosed {p.st}"] if p.st else [])
    if '{{' in body or '}}' in body: probs.append('hole')
    if probs: bad+=1; print(f.name, probs)
print('files with problems:',bad)
