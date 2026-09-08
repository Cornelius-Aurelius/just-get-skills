from pathlib import Path
import gzip,json,hashlib,re
root=Path(__file__).parent
required=['index.html','styles.css','app.js','runtime.json.gz','runtime-manifest.json','CNAME','robots.txt','sitemap.xml','site.webmanifest','favicon.png','favicon.ico','favicon-48x48.png','apple-touch-icon.png','icon-192.png','icon-512.png','just-get-skills-logo.png','just-get-skills-share.png','llms.txt','site-info.json','404.html']
missing=[x for x in required if not (root/x).exists()]
assert not missing, f'Missing files: {missing}'
html=(root/'index.html').read_text()
assert 'https://skills.corneliusaurelius.com/' in html
assert 'Cornelius Aurelius' in html
assert 'WebApplication' in html and 'WebSite' in html and 'Person' in html
assert '/favicon.png' in html and '/favicon.ico' in html
head=re.search(r'<head>(.*?)</head>',html,re.S).group(1)
assert 'noindex' not in head, 'Homepage accidentally noindexed'
raw=gzip.decompress((root/'runtime.json.gz').read_bytes())
data=json.loads(raw)
skills=data.get('skills',data.get('s',[])); conns=data.get('connections',data.get('c',[]))
assert len(skills)==12840, len(skills)
assert len(conns)==19059, len(conns)
manifest=json.loads((root/'runtime-manifest.json').read_text())
assert manifest['skills_loaded']==12840
assert manifest['validated_explicit_connections_loaded']==19059
assert (root/'CNAME').read_text().strip()=='skills.corneliusaurelius.com'
site=json.loads((root/'site-info.json').read_text())
assert site['creator']['name']=='Cornelius Aurelius'
assert site['runtime']['canonical_skills']==12840 and site['runtime']['materialised_explicit_skill_links']==19059
assert hashlib.sha256((root/'favicon.png').read_bytes()).hexdigest()=='a7ace7c0d351f83723e837f090c4958f2ae114354ac91d5f379d65f9bcf3859f'
print('VALIDATION_OK')
print('skills',len(skills),'connections',len(conns))
print('favicon_sha256',hashlib.sha256((root/'favicon.png').read_bytes()).hexdigest())
print('runtime_sha256',hashlib.sha256((root/'runtime.json.gz').read_bytes()).hexdigest())
