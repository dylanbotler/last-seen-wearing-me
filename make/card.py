"""Writes card.html to the path given: three posters and the title, 1200x630."""
import re, sys, pathlib
docs = pathlib.Path(__file__).resolve().parent.parent / 'docs'
page = (docs / 'index.html').read_text()
def poster(name, x, y, turn):
    a = re.search(r'<article class="%s[^>]*>.*?</article>' % name, page, re.S).group(0)
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:360px;transform:rotate({turn}deg)">{a}</div>'
out = f'''<!doctype html><meta charset="utf-8"><base href="{docs.as_uri()}/"><link rel="stylesheet" href="style.css">
<style>body{{width:1200px;height:630px;overflow:hidden;position:relative;background:linear-gradient(#1d2b4a,#6d5f80)}}
article{{left:0!important;margin:0!important;width:300px!important}}
h1{{position:absolute;left:0;right:0;top:44px;text-align:center;font-size:66px}}</style>
<h1>Last Seen Wearing Me</h1>{poster('umb',90,165,-2)}{poster('tooth',460,175,1)}{poster('mit',830,165,2)}'''
pathlib.Path(sys.argv[1]).write_text(out)
