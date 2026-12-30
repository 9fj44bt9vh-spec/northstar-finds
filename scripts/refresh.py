"""Safe catalog ranking from operator-supplied metrics. No fabricated trend data."""
import csv,json,pathlib,datetime
ROOT=pathlib.Path(__file__).resolve().parents[1]
products=json.loads((ROOT/'data/products.json').read_text())
metrics={}
p=ROOT/'data/metrics.csv'
if p.exists():
 with p.open(newline='') as f:
  for row in csv.DictReader(f):
   metrics[row['id']]=row
for product in products:
 row=metrics.get(product['id'],{})
 for key in ('popularity','search_interest'):
  if row.get(key):product[key]=max(0,min(100,float(row[key])))
 sales=max(0,int(row.get('orders_30d') or 0))
 gross=float(product['price'])-float(product['cost'])-float(product['shipping'])
 margin=gross/float(product['price']) if float(product['price'])>0 else -1
 product['rank_score']=round(.3*product['popularity']+.25*product['search_interest']+.25*min(100,sales*5)+.2*max(0,min(100,margin*200)),2)
 product['needs_review']=bool(margin<.25 or not product.get('approved') or not product.get('checkout_url'))
products.sort(key=lambda x:x['rank_score'],reverse=True)
(ROOT/'data/products.json').write_text(json.dumps(products,indent=2,ensure_ascii=False)+'\n')
report=['# NorthStar catalog review','',f'Generated {datetime.date.today().isoformat()}','', 'Scores use operator-entered metrics, not live external trend feeds.','']
for x in products:report.append(f"- {x['name']}: score {x['rank_score']}, {'HOLD / review' if x['needs_review'] else 'eligible for live checkout'}")
(ROOT/'data/review.md').write_text('\n'.join(report)+'\n')
print('\n'.join(report))
