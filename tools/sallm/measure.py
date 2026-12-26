"""How the numbers and the chart on /sallm/ were measured: 5 facts, 20 other subjects, 5 questions.

Run it with a Python that has sallm-agent, against the isolated SALLAMA demo (tools/sallama/demo.py serve):
    python measure.py 2      # writes long2.json; its numbers go to data/sallm_long.json
"""
import sys,json,time,shutil,random
from pathlib import Path
from sallm import Agent, EmbeddingProfile
B="http://localhost:11499"; seed=int(sys.argv[1]); random.seed(seed)
d=Path(f"long{seed}"); d.mkdir(exist_ok=True)
a=Agent(model="ollama_chat/gemma4:e2b-it-qat",api_base=B,embedding_profile=EmbeddingProfile(api_base=B),tools={},state_path=d/"state.db",session_id=f"long-{time.time():.0f}",think=False)
facts=[("The greenhouse door code is FERN-4182.","What is the greenhouse door code?","4182"),
("Our supplier for seed trays is Halvorsen Plast.","Who supplies our seed trays?","Halvorsen"),
("The irrigation pump was serviced on 3 October.","When was the irrigation pump serviced?","3"),
("Bed seven grows Black Krim tomatoes.","What grows in bed seven?","Krim"),
("The night temperature must stay above 11 degrees.","What is the lowest night temperature allowed?","11")]
topics=["clouds","tides","glass","paper","bridges","clocks","honey","maps","salt","kites","trains","lenses","ropes","canals","bells","ink","wool","sails","bricks","mirrors"]
est=lambda t:max(1,len(t)//4)
rows=[]
def turn(t,kind):
    s=time.time(); r=a.ask(t); rc=r["receipt"]
    full=sum(est(str(m["content"])) for m in a.messages)
    rows.append(dict(kind=kind,q=t,a=r["answer"],full=full,sent=rc["total_tokens"],sections={x["name"]:x["tokens"] for x in rc["sections"]},omitted=rc["omitted_messages"],hits=len(rc["retrieved"]),s=round(time.time()-s,2)))
for f,_,_ in facts: turn("Please remember: "+f,"fact")
for t in topics: turn(f"Different subject: {t}. Tell me in about 120 words how {t} have been made or used through history.","filler")
for _,q,n in facts:
    turn(q,"recall"); rows[-1]["ok"]=n.lower() in rows[-1]["a"].lower()
json.dump(rows,open(f"long{seed}.json","w"),indent=1)
print(seed,"recall",[r["ok"] for r in rows if r["kind"]=="recall"],"last full",rows[-1]["full"],"sent",rows[-1]["sent"],"max sent",max(r["sent"] for r in rows),"time",sum(r["s"] for r in rows))
