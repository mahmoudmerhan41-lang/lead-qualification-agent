"""Explainable lead qualification and routing agent."""
from __future__ import annotations
import csv, io
from dataclasses import dataclass, field

NEED_KEYWORDS={"automation":20,"chatbot":20,"agent":20,"rag":15,"whatsapp":15,"n8n":15,"integration":10}
@dataclass
class Lead:
    name:str; company:str; email:str; budget_usd:float=0; employees:int=1
    need:str=""; timeline_days:int=90; score:int=0; reasons:list=field(default_factory=list)
    @property
    def tier(self): return "hot" if self.score>=70 else "warm" if self.score>=40 else "nurture"
    @property
    def next_action(self):
        return {"hot":"Book a discovery call within 24 hours","warm":"Send case study and follow up in 3 days","nurture":"Add to monthly newsletter"}[self.tier]

def qualify(lead: Lead) -> Lead:
    lead.score=0; lead.reasons=[]
    for points,ok,why in [
        (30,lead.budget_usd>=1000,f"budget ${lead.budget_usd:,.0f}"),
        (15,300<=lead.budget_usd<1000,"mid-range budget"),
        (20,lead.timeline_days<=30,f"urgent timeline ({lead.timeline_days}d)"),
        (10,lead.employees>=20,f"company size {lead.employees}"),
        (5,lead.email.split("@")[-1] not in {"gmail.com","yahoo.com","hotmail.com"},"business email"),
    ]:
        if ok: lead.score+=points; lead.reasons.append(f"+{points} {why}")
    need=lead.need.lower()
    for kw,points in NEED_KEYWORDS.items():
        if kw in need: lead.score+=points; lead.reasons.append(f"+{points} needs {kw}")
    lead.score=min(lead.score,100)
    return lead

def follow_up(lead: Lead) -> str:
    return (f"Hi {lead.name}, thanks for reaching out from {lead.company}. "
            f"Based on your need ({lead.need}), I can share a short plan and timeline. "
            f"Would a 20-minute call this week work?")

def score_csv(text:str):
    rows=list(csv.DictReader(io.StringIO(text))); out=[]
    for r in rows:
        lead=Lead(r["name"],r["company"],r["email"],float(r.get("budget_usd") or 0),
                  int(r.get("employees") or 1),r.get("need",""),int(r.get("timeline_days") or 90))
        out.append(qualify(lead))
    return sorted(out,key=lambda x:x.score,reverse=True)

if __name__=="__main__":
    leads=[Lead("Sara","Nile Retail","sara@nileretail.com",2500,45,"WhatsApp chatbot with RAG",14),
           Lead("Omar","Solo Shop","omar@gmail.com",100,2,"a logo",120)]
    for lead in map(qualify,leads):
        print(lead.name,lead.score,lead.tier,lead.next_action); print(" ",lead.reasons); print(" ",follow_up(lead))
