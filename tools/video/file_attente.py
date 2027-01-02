#!/usr/bin/env python3
"""File des reels d'essai de Beto Jewelry, publiés par l'API officielle de Meta avec un son de la bibliothèque Meta (audio_configuration).
Toujours en reel d'essai, passage MANUEL. Jamais dans le fil. Une seule publication par passage.
  file_attente.py sons            vérifie chaque son (lecture seule)
  file_attente.py essai CLE       crée le conteneur et attend FINISHED, NE PUBLIE PAS
  file_attente.py tour            publie le reel dû le plus ancien qui n'est pas encore sorti (1 au maximum)
  file_attente.py publie CLE      publie ce reel précis (réservé d'abord dans la table reel_queue)
  file_attente.py etat            ce qui est sorti, ce qui reste"""
import json,sys,time,datetime as dt,os,re
from zoneinfo import ZoneInfo
sys.path.insert(0,os.environ.get('STUDIO','tools/video'))
from meta_direct import get,post,_curl,GRAPH,IG_USER
TZ=ZoneInfo('America/Toronto'); H=os.path.dirname(os.path.abspath(__file__)); Q=json.load(open(f'{H}/queue.json')); J=f'{H}/journal.json'
jl=lambda: json.load(open(J)) if os.path.exists(J) else {}
nz=lambda s: re.sub(r'\W+','',(s or '').lower())[:260]
def sortis():
    r=get(f'{IG_USER}/media',{'fields':'id,caption,timestamp,permalink','limit':'60'})
    if 'data' not in r: print(json.dumps({'ok':False,'erreur':'liste des reels illisible','detail':r},ensure_ascii=False)); sys.exit(1)
    return r['data']
def conteneur(q):
    f={'media_type':'REELS','video_url':q['video_url'],'caption':q['caption'],'trial_params':json.dumps({'graduation_strategy':'MANUAL'}),'thumb_offset':str(q.get('thumb_offset') or 0),'audio_configuration':json.dumps({'audio_id':q['audio_id'],'audio_volume':100})}
    if q.get('ia'): f['is_ai_generated']='true'
    c=post(f'{IG_USER}/media',f,120)
    if 'id' not in c: return None,c
    for _ in range(60):
        s=get(c['id'],{'fields':'status_code,status'})
        if s.get('status_code') in('FINISHED','ERROR','EXPIRED'): break
        time.sleep(5)
    return c['id'],s
def main(a):
    if a[0]=='sons':
        for i in sorted({q['audio_id'] for q in Q}): print(i,json.dumps(get(i,{'user_id':IG_USER}),ensure_ascii=False)[:400])
    elif a[0]=='essai':
        q=[x for x in Q if x['key']==a[1]][0]; print(json.dumps(conteneur(q),ensure_ascii=False))
    else:
        L=sortis(); S={nz(m.get('caption')) for m in L}; j=jl(); fait=lambda q: q['key'] in j or nz(q['caption']) in S; now=dt.datetime.now(TZ)
        R=[q for q in Q if not fait(q)]
        if a[0]=='etat': print(json.dumps({'sortis':[q['key'] for q in Q if fait(q)],'restent':[(q['key'],q['at']) for q in R]},ensure_ascii=False)); return
        due=[q for q in R if q['video_url'] and dt.datetime.fromisoformat(q['at']).replace(tzinfo=TZ)<=now+dt.timedelta(minutes=5)]
        if not due and a[0]!='publie': print(json.dumps({'ok':True,'rien':'aucun reel dû'},ensure_ascii=False)); return
        last=max((dt.datetime.strptime(m['timestamp'],'%Y-%m-%dT%H:%M:%S%z') for m in L),default=None)
        if last and (now-last).total_seconds()<50*60: print(json.dumps({'ok':True,'rien':'un reel est sorti il y a moins de 50 minutes'},ensure_ascii=False)); return
        if a[0]=='publie': due=[q for q in Q if q['key']==a[1] and not fait(q)]
        if not due: print(json.dumps({'ok':False,'erreur':'déjà sorti ou clé inconnue'},ensure_ascii=False)); return
        q=due[0]; c,s=conteneur(q)
        if not c or s.get('status_code')!='FINISHED': print(json.dumps({'ok':False,'cle':q['key'],'erreur':'conteneur refusé, rien publié','detail':s},ensure_ascii=False)); sys.exit(1)
        j[q['key']]={'conteneur':c,'a':now.isoformat()}; json.dump(j,open(J,'w'))
        r=post(f'{IG_USER}/media_publish',{'creation_id':c},120)
        if 'id' not in r: j[q['key']]['incertain']=r; json.dump(j,open(J,'w')); print(json.dumps({'ok':False,'cle':q['key'],'erreur':'réponse de publication sans identifiant : vérifier avec etat avant tout nouvel essai','detail':r},ensure_ascii=False)); sys.exit(1)
        m=get(r['id'],{'fields':'permalink,timestamp'}); j[q['key']]['media_id']=r['id']; json.dump(j,open(J,'w')); print(json.dumps({'ok':True,'cle':q['key'],'media_id':r['id'],'permalink':m.get('permalink'),'publie_a':m.get('timestamp')},ensure_ascii=False))
main(sys.argv[1:] or ['etat'])
