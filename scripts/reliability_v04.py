"""Nominal Cohen's kappa, per variable, on two frozen human-coded CSVs.
Usage: python scripts/reliability_v04.py --level unit a.csv b.csv
       python scripts/reliability_v04.py --level posting a.csv b.csv
CSV output is aggregate-only; no source text is printed.
Blank is missing/not applicable; 0 is a valid code. Multilabel experience
is assessed as binary presence per field, only where both coders coded a set.
"""
import argparse, csv, collections, sys

UNIT="function_primary function_secondary beneficiary communication_direction participation_level impact_topics_named risk_direction engagement_purpose internal_change".split()
POST="org_placement role_type geo_scope rights_holders standards_named decision_authority purpose_growth purpose_risk purpose_reputation purpose_trust purpose_benefit purpose_license purpose_accountability slo_acceptance slo_trust slo_fair_process beneficiary_overall absent_disclosure absent_accountability absent_decision_rights absent_grievance".split()
EXPERIENCE="public_relations_communications media_spokesperson marketing_advertising public_corporate_affairs government_relations_public_policy land_use_permitting community_relations_engagement community_benefits_work philanthropy_csr nonprofit_management economic_development public_private_partnerships social_performance_standards indigenous_tribal_relations infrastructure_energy_utilities extractive_industries data_center_industry political_campaigns program_project_management legal_negotiation sales_business_development general other".split()

def load(path,key,fields):
    with open(path,encoding="utf-8-sig",newline="") as f:
        reader=csv.DictReader(f)
        required={key,"coder","coder_type","coding_status",*fields}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError(f"Missing columns in {path}: {required-set(reader.fieldnames or [])}")
        result={}
        for row in reader:
            k=row[key].strip()
            if not k or k in result:
                raise ValueError("Blank or duplicate ID")
            if row["coding_status"]!="complete" or row["coder_type"].lower()!="human" or not row["coder"].strip():
                raise ValueError("All sampled rows must be complete and labeled human before reliability")
            result[k]=row
    if not result or len({r["coder"] for r in result.values()})!=1:
        raise ValueError("One nonempty human coder per file required")
    return result

def metric(pairs):
    n=len(pairs)
    if not n:
        return n,"",""
    a=collections.Counter(x for x,y in pairs)
    b=collections.Counter(y for x,y in pairs)
    po=sum(x==y for x,y in pairs)/n
    pe=sum(a[k]*b[k] for k in a.keys()|b.keys())/n**2
    return n,round(po,6),round((po-pe)/(1-pe),6) if pe<1 else "undefined_constant"

def calculate(a,b,field,eligible,transform=None):
    pairs=[]; a_missing=b_missing=0
    for k in eligible:
        x,y=a[k][field].strip(),b[k][field].strip()
        if not x:a_missing+=1
        if not y:b_missing+=1
        if x and y:
            pairs.append((transform(x),transform(y)) if transform else (x,y))
    n,po,kappa=metric(pairs)
    return [len(eligible),n,a_missing,b_missing,po,kappa]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--level",choices=["unit","posting"],required=True)
    p.add_argument("a");p.add_argument("b")
    args=p.parse_args()
    unit=args.level=="unit"
    key="unit_id" if unit else "posting_id"
    fields=UNIT+["experience_field","section","unit_sha256","posting_id"] if unit else POST
    a,b=load(args.a,key,fields),load(args.b,key,fields)
    if set(a)!=set(b):
        raise ValueError("Coder files have different sampled IDs")
    if next(iter(a.values()))["coder"]==next(iter(b.values()))["coder"]:
        raise ValueError("Distinct human coders required")
    ids=sorted(a)
    if unit and any(any(a[k][f]!=b[k][f] for f in ("section","unit_sha256","posting_id")) for k in ids):
        raise ValueError("Frozen unit metadata differs between coders")
    w=csv.writer(sys.stdout)
    w.writerow(["variable","eligible_n","paired_n","coder_a_blank","coder_b_blank","observed_agreement","cohen_kappa"])
    eligible=[k for k in ids if a[k]["section"] in ("about","responsibilities")] if unit else ids
    for field in (UNIT if unit else POST):
        w.writerow([field,*calculate(a,b,field,eligible)])
    if unit:
        q=[k for k in ids if a[k]["section"] in ("minimum_qualifications","preferred_qualifications")]
        for code in EXPERIENCE:
            w.writerow(["experience_field:"+code,*calculate(a,b,"experience_field",q,lambda x:str(int(code in {v.strip() for v in x.split(";")})))])
if __name__=="__main__":
    main()
