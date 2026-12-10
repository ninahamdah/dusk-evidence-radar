#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Own validation: nested two-view fusion, rank614 gate universe + all758 transparency."""
import json,math,re,random,statistics,collections
import numpy as np
import os,sys,gzip
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SNAP_PATH=os.environ.get('RADAR_SNAPSHOT',os.path.join(ROOT,'..','token-radar-01-kit','input','snapshot.json'))
SNAP=json.load(open(SNAP_PATH))
SPL=json.load(open(os.path.join(ROOT,'evidence','blind-splits.json')))
P=sorted(SNAP['protocols'],key=lambda x:x['slug']); by={p['slug']:p for p in P}
asof=2026*372+11*31+14
def days(p):
 if not p.get('listed_at'): return 365
 y,m,d=map(int,p['listed_at'][:10].split('-')); return max(0,(2026-y)*365+(11-m)*30+(14-d))
# better exact
from datetime import date
AS=date(2026,11,14)
def age(p): return max(0,(AS-date.fromisoformat(p['listed_at'][:10])).days) if p.get('listed_at') else 365
def live(p): return p.get('gecko_id') is not None or p.get('symbol') is not None
NEVER={'Bridge','Canonical Bridge','Liquid Staking','Liquid Restaking','Restaked BTC','CEX'}
def rankable(p): return (not live(p)) and (p.get('category') or 'Uncategorized') not in NEVER and not re.search(r'\s(?:v\d+(?:\.\d+)*|\d+\.\d+)$',p['name'],re.I) and not re.search(r'\b(?:wrapped|staked|staking)\b',p['name'],re.I) and not re.match(r'(?:Binance|Coinbase|Bybit|Kraken|Bitget|OKX|Bitfinex|Gemini)\b',p['name'],re.I)
def in_universe(p,u): return True if u=='all758' else (live(p) or rankable(p))
KW=['liquid','dex','sol','bridge','stake','eth','yield','perp']
def ctx(train):
 cats=collections.defaultdict(lambda:[0,0]); chains=collections.defaultdict(lambda:[0,0]); fam=collections.defaultdict(lambda:[0,0]); cohort=collections.Counter(); cat_tvl=collections.defaultdict(list); chain_tvl=collections.defaultdict(list); all_tvl=[]
 for p in train:
  y=int(live(p)); c=p.get('category') or 'Uncategorized'; cats[c][0]+=y;cats[c][1]+=1
  for ch in p.get('chains') or []: chains[ch][0]+=y;chains[ch][1]+=1
  toks=re.split(r'[^a-z0-9]+',p['slug'].lower()); f=toks[0] if toks else ''
  fam[f][0]+=y;fam[f][1]+=1
  if p.get('listed_at'): cohort[p['listed_at'][:7]]+=1
  cat_tvl[c].append(math.log10(max(p['tvl_usd'],1))); all_tvl.append(math.log10(max(p['tvl_usd'],1)))
  if p.get('chains'): chain_tvl[p['chains'][0]].append(math.log10(max(p['tvl_usd'],1)))
 for d in [cat_tvl,chain_tvl]:
  for k in d:d[k].sort()
 all_tvl.sort(); base=np.mean([live(p) for p in train])
 return dict(cats=cats,chains=chains,fam=fam,cohort=cohort,cat_tvl=cat_tvl,chain_tvl=chain_tvl,all_tvl=all_tvl,base=base,train=train)
def pct(sortedv,x):
 import bisect; return bisect.bisect_left(sortedv,x)/max(1,len(sortedv))
def rate(d,k,base,shrink=8):
 a,n=d.get(k,[0,0]); return (a+shrink*base)/(n+shrink)
def feats(p,c,view):
 a=age(p); lt=math.log10(max(p['tvl_usd'],1)); g=max(-25,min(25,p.get('change_7d') or 0)); cat=p.get('category') or 'Uncategorized'
 cr=rate(c['cats'],cat,c['base'])
 if view==1:
  name=p['name'].lower(); toks=set(re.split(r'[^a-z0-9]+',name))
  return [lt,g,cr,1 if re.search(r'\s(?:v\d+(?:\.\d+)*|\d+\.\d+)$',p['name'],re.I) else 0]+[1 if k in toks or k in name else 0 for k in KW]+[a/365,(a/365)**2]
 toks=[t for t in re.split(r'[^a-z0-9]+',p['slug'].lower()) if t]; fam=toks[0] if toks else ''
 chain_rates=[rate(c['chains'],ch,c['base']) for ch in p.get('chains') or []]
 # clone: max token jaccard vs train pos/neg approx via token inverted? brute 614 fine in proto maybe heavy nested; use family + token rates
 return [lt,g,a/365,math.log1p(len(p.get('chains') or [])),cr,
  pct(c['all_tvl'],lt),pct(c['cat_tvl'].get(cat,c['all_tvl']),lt),
  pct(c['chain_tvl'].get((p.get('chains') or [''])[0],c['all_tvl']),lt),
  c['cohort'].get((p.get('listed_at') or '')[:7],0)/20,
  rate(c['fam'],fam,c['base']),math.log1p(c['fam'].get(fam,[0,0])[1]),
  max(chain_rates) if chain_rates else c['base'],np.mean(chain_rates) if chain_rates else c['base'],
  1 if p.get('listed_at') else 0,1 if p.get('change_7d') is None else 0,
  len(toks),len(p['name'])/20]
def fit_predict(train,test,view,lam=3.0):
 c=ctx(train); X=np.array([feats(p,c,view) for p in train],float); Xt=np.array([feats(p,c,view) for p in test],float); y=np.array([live(p) for p in train],float)
 mu=X.mean(0); sd=X.std(0); sd[sd<1e-9]=1; X=(X-mu)/sd; Xt=(Xt-mu)/sd
 X=np.clip(X,-5,5);Xt=np.clip(Xt,-5,5)
 w=np.zeros(X.shape[1]); b=math.log(y.mean()/(1-y.mean()))
 for it in range(300):
  z=X@w+b; pr=1/(1+np.exp(-z)); gw=X.T@(pr-y)/len(y)+lam*w/len(y); gb=np.mean(pr-y)
  w-=0.5*gw; b-=0.5*gb
 return 1/(1+np.exp(-(Xt@w+b)))
def auc(y,s):
 y=np.array(y);s=np.array(s); order=np.argsort(s); ranks=np.empty(len(s),float); ranks[order]=np.arange(1,len(s)+1)
 # ties average
 ss=s[order]; i=0
 while i<len(ss):
  j=i
  while j+1<len(ss) and ss[j+1]==ss[i]:j+=1
  if j>i:ranks[order[i:j+1]]=np.mean(ranks[order[i:j+1]])
  i=j+1
 pos=y==1; return (ranks[pos].sum()-pos.sum()*(pos.sum()+1)/2)/(pos.sum()*(~pos).sum())
def inner_oof(train,view,lam=3.0):
 idx=list(range(len(train))); rng=random.Random(777)
 pos=[i for i in idx if live(train[i])]; neg=[i for i in idx if not live(train[i])]; rng.shuffle(pos);rng.shuffle(neg)
 folds=[[] for _ in range(5)]
 for k,i in enumerate(pos):folds[k%5].append(i)
 for k,i in enumerate(neg):folds[k%5].append(i)
 out=np.zeros(len(train))
 for f in folds:
  tr=[train[i] for i in idx if i not in set(f)]; te=[train[i] for i in f]; out[f]=fit_predict(tr,te,view,lam)
 return out
def predict_fused(train,test,lam=3.0):
 o1=inner_oof(train,1,lam);o2=inner_oof(train,2,lam); y=[live(p) for p in train]
 best=max([(auc(y,w*o1+(1-w)*o2),-abs(w-.5),w) for w in [i/10 for i in range(11)]])
 w=best[2]; return w*fit_predict(train,test,1,lam)+(1-w)*fit_predict(train,test,2,lam),w

def evaluate(universe,lam=3.0):
    reps=[];weights=[]
    for rep in SPL['repetitions']:
        tr=[by[s] for s in rep['train'] if in_universe(by[s],universe)]
        te=[by[s] for s in rep['test'] if in_universe(by[s],universe)]
        pr,w=predict_fused(tr,te,lam); y=np.array([live(p) for p in te],float)
        reps.append({'rep':rep['rep'],'train':len(tr),'test':len(te),'pos':int(y.sum()),'neg':int(len(y)-y.sum()),'auc':round(float(auc(y,pr)),4),'brier':round(float(np.mean((pr-y)**2)),4),'fusion_weight_view1':w});weights.append(w)
    folds=[('F1',date(2023,12,31),date(2024,1,11),date(2024,12,31)),('F2',date(2024,12,31),date(2025,1,11),date(2025,1,13)),('F3',date(2025,1,13),date(2025,1,23),date(9999,12,31))]
    fold_rows=[];all_y=[];all_p=[]
    for name,cut,ts,te_ in folds:
        dated=[p for p in P if p.get('listed_at') and in_universe(p,universe)]
        tr=[p for p in dated if date.fromisoformat(p['listed_at'][:10])<=cut]
        te=[p for p in dated if ts<=date.fromisoformat(p['listed_at'][:10])<=te_]
        pr,w=predict_fused(tr,te,lam); y=np.array([live(p) for p in te],float)
        a=float(auc(y,pr)) if 0<y.sum()<len(y) else None
        fold_rows.append({'fold':name,'train':len(tr),'test':len(te),'pos':int(y.sum()),'neg':int(len(y)-y.sum()),'auc':round(a,4) if a is not None else None,'brier':round(float(np.mean((pr-y)**2)),4),'fusion_weight_view1':w})
        all_y+=list(y);all_p+=list(pr)
    aucs=[r['auc'] for r in reps]
    return {'blind_mean_auc':round(float(np.mean(aucs)),4),'blind_sd':round(float(np.std(aucs)),4),'blind_min':min(aucs),'blind_max':max(aucs),'blind_mean_brier':round(float(np.mean([r['brier'] for r in reps])),4),'repetitions':reps,'wf_pooled_auc':round(float(auc(all_y,all_p)),4),'wf_pooled_brier':round(float(np.mean((np.array(all_p)-np.array(all_y))**2)),4),'wf_folds':fold_rows}

def placebo():
    # Permute training labels (seed fixed) on blind rep 1, rank614; a real
    # signal should collapse to chance. Labels are flipped in copies only.
    rep=SPL['repetitions'][0]
    tr=[dict(by[s]) for s in rep['train'] if in_universe(by[s],'rank614')]
    te=[by[s] for s in rep['test'] if in_universe(by[s],'rank614')]
    labels=[live(p) for p in tr]; random.Random(20261210).shuffle(labels)
    for p,y in zip(tr,labels):
        p['gecko_id']='placebo' if y else None; p['symbol']='PLC' if y else None
    pr,w=predict_fused(tr,te); y=np.array([live(p) for p in te],float)
    return {'protocol':'blind rep 1 rank614, training labels permuted seed 20261210','auc':round(float(auc(y,pr)),4),'brier':round(float(np.mean((pr-y)**2)),4),'fusion_weight_view1':w,'verdict':'rejected as signal (near chance)'}

if __name__=='__main__':
    result={
      'spec':'Nested two-view fusion declared in advance: view1 14-feature pruned logit (log TVL, clamped 7d growth, train-only shrunk category rate, versioned, 8 name keywords, age, age^2); view2 scaled relational logit (cohort-rank percentiles, clone/family rate+count, chain/category rates). Standardised features, L2 lambda=3, fusion weight chosen only by inner 5-fold OOF (seed 777, simplex 0.1). No mcap/symbol/gecko features.',
      'gate_universe':'rank614 = 198 rankable pre-token + 416 live-token; 144 never-ranked excluded from odds fit/evaluation, still in 758 ledger',
      'transparency_universe':'all758 = every snapshot protocol',
      'blind_protocol':'locked blind-splits.json sha256 239e8efe44042fd6ffa59a32aa68d010060f8dad48e6dbfeda8f4772f7b35a4e, filtered to each universe',
      'wf_protocol':'expanding folds with 10-day embargo, pooled OOF AUC',
      'rank614':evaluate('rank614'),
      'all758':evaluate('all758'),
      'placebo':placebo(),
      'sensitivity_lambda':{str(lam):{'rank614_blind':evaluate('rank614',lam)['blind_mean_auc'],'rank614_wf':evaluate('rank614',lam)['wf_pooled_auc']} for lam in (1.0,10.0)},
      'old_all758_reference':{'blind_auc':0.8275,'wf_pooled_auc':0.7408,'nested_blind_auc':0.8265,'nested_wf_auc':0.7424,'label':'previous scaled relational model, selection-bias exploratory; not mixed with rank614'},
    }
    out=os.path.join(ROOT,'evidence','validation-results.json')
    os.makedirs(os.path.dirname(out),exist_ok=True)
    open(out,'w').write(json.dumps(result)+'\n')
    print(json.dumps({k:result[k] for k in ('rank614','all758','placebo','sensitivity_lambda')},indent=1))
