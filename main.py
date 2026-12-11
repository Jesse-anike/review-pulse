from __future__ import annotations
import argparse,json,re
from collections import Counter
from pathlib import Path
from ai_client import complete
POS={"great","excellent","love","easy","fast","helpful","reliable","perfect","good","smooth","recommend"}; NEG={"bad","poor","slow","broken","late","rude","waste","difficult","terrible","missing","expensive","issue"}
THEMES={"delivery":["delivery","shipping","arrived","late","courier"],"quality":["quality","broken","damaged","defect","durable"],"price":["price","expensive","cost","value","cheap"],"usability":["easy","difficult","interface","confusing","install"],"support":["support","agent","helpful","response","rude"]}
def sentiment(text: str) -> str:
 w=set(re.findall(r"[a-z]+",text.lower())); score=len(w&POS)-len(w&NEG); return "positive" if score>0 else "negative" if score<0 else "neutral"
def analyze(rows: list[dict]) -> dict:
 sentiments=Counter(); themes=Counter(); flagged=[]
 for i,row in enumerate(rows,1):
  text=str(row["review"]); s=sentiment(text); sentiments[s]+=1; found=[k for k,terms in THEMES.items() if any(t in text.lower() for t in terms)]; themes.update(found)
  if s=="negative": flagged.append({"index":i,"review":text,"themes":found})
 ratings=[float(x["rating"]) for x in rows if x.get("rating") not in (None,"")]
 return {"review_count":len(rows),"sentiment_counts":dict(sentiments),"average_rating":round(sum(ratings)/len(ratings),2) if ratings else None,"top_themes":themes.most_common(),"negative_reviews":flagged}
def ai_summary(rows):
 data="\n".join(f"- {x['review']}" for x in rows); return complete("Summarize recurring customer praise, complaints, and suggested product improvements. Distinguish observed feedback from recommendations. Do not invent counts.\n\nREVIEWS:\n"+data,"You are a product research analyst. Ground every observation in the supplied reviews.")
def main():
 p=argparse.ArgumentParser(); s=p.add_subparsers(dest="cmd",required=True); a=s.add_parser("analyze"); a.add_argument("file"); q=s.add_parser("summarize"); q.add_argument("file"); q.add_argument("--ai",action="store_true"); x=p.parse_args(); rows=[json.loads(z) for z in Path(x.file).read_text().splitlines() if z.strip()]
 if x.cmd=="analyze": print(json.dumps(analyze(rows),indent=2))
 else:
  if not x.ai: p.error("Use --ai for an LLM summary")
  print(ai_summary(rows))
if __name__=="__main__":main()
