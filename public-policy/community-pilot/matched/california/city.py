import requests
url="https://data.sfgov.org/resource/pitq-e56w.csv"
fields="filing_id_number,fppc_id,filer_name,calculated_amount,calculated_date,form_type,transaction_id,transaction_last_name,transaction_amount_1,transaction_description,intermediary_last_name,entity_code,memo_code,filing_version,filing_date,data_as_of"
where="calculated_date >= '2023-01-01' and calculated_date < '2027-01-01'"
def get(**kw):
 r=requests.get(url,params={"$"+k:v for k,v in kw.items()},timeout=110)
 r.raise_for_status()
 return r.content
print(get(select="form_type, count(*)",where=where,group="form_type")[:500],flush=True)
print(get(select="filing_version, count(*)",where=where,group="filing_version")[:500],flush=True)
for y in range(2023,2027):
 b=get(select=fields,where=f"calculated_date >= '{y}-01-01' and calculated_date < '{y+1}-01-01'",limit=1000000)
 print(y,len(b),flush=True)
 open(str(y)+".csv","wb").write(b)
