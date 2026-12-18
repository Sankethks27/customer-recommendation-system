"""Deterministic source ingestion and historical recommendation preparation.

Customer-level artifacts and row audits must remain local. Catalog descriptions
and support are learned only from the explicitly supplied historical partition.
"""
from pathlib import Path
import re
import numpy as np
import pandas as pd

FIELDS=['invoice_no','stock_code','description','quantity','invoice_date','unit_price','customer_id','country']
ALIASES={'invoice':'invoice_no','invoiceno':'invoice_no','stockcode':'stock_code','description':'description','quantity':'quantity','invoicedate':'invoice_date','price':'unit_price','unitprice':'unit_price','customerid':'customer_id','country':'country'}
STANDARD_MERCHANDISE_PATTERN=r'[0-9]{5}[A-Z]*'
# Conservative rule-based policy, not an official product classification.
SERVICE_OR_ADMIN_CODES=frozenset({'POST','DOT','C2','BANK CHARGES','AMAZONFEE','D','M','S','B','CRUK','ADJUST','ADJUST2','TEST001','TEST002','GIFT'})
POLICY_VERSION='1.0.0'
PURCHASE_COLUMNS=['source_row_id','source_sheet','source_excel_row','invoice_no','stock_code','description','quantity','invoice_date','unit_price','customer_id','country','partition']
INTERACTION_COLUMNS=['customer_id','stock_code','line_count','invoice_count','total_quantity','first_purchase_at','last_purchase_at','implicit_feedback']
CATALOG_COLUMNS=['stock_code','description','description_observed_at','description_source_row_id','first_purchase_at','last_purchase_at','distinct_customers','purchase_line_count']

def clean_id(s):
    """Match the exact Day 1 identifier normalization."""
    return s.astype('string').str.strip().str.replace(r'^([0-9]+)\.0+$',r'\1',regex=True).str.upper()

def clean_text(s):
    """Normalize Unicode and whitespace, preserving text and genuine missingness."""
    s=s.astype('string').str.normalize('NFKC').str.replace(r'\s+',' ',regex=True).str.strip()
    return s.mask(s.eq('').fillna(False))

def read_source(path):
    frames=[]; inventory=[]; offset=0
    with pd.ExcelFile(path,engine='openpyxl') as book:
        for sheet in book.sheet_names:
            print('Reading workbook sheet:',sheet,flush=True)
            frame=pd.read_excel(book,sheet_name=sheet,dtype=object,keep_default_na=False,na_values=[''])
            mapped=[ALIASES.get(re.sub(r'[^a-z0-9]','',str(c).lower())) for c in frame.columns]
            if len(mapped)!=8 or None in mapped or set(mapped)!=set(FIELDS) or len(set(mapped))!=8:
                raise ValueError(f'Unexpected source headers in sheet {sheet!r}; compare with Day 1.')
            frame.columns=mapped;frame=frame[FIELDS].copy()
            n=len(frame);frame['source_sheet']=sheet;frame['source_excel_row']=np.arange(2,n+2,dtype=np.int64);frame['source_row_id']=np.arange(offset+1,offset+n+1,dtype=np.int64);offset+=n
            frames.append(frame);inventory.append({'sheet':sheet,'rows':n,'source_columns':8})
    return pd.concat(frames,ignore_index=True),inventory

def normalize_source(raw):
    """Produce canonical fields and the original Day 1 flags; do not remove rows."""
    missing={}
    for col in FIELDS:
        text=raw[col].astype('string').str.strip()
        missing[col]=raw[col].isna()|text.eq('').fillna(False)
    invoice=clean_id(raw['invoice_no']);stock=clean_id(raw['stock_code']);customer=clean_id(raw['customer_id'])
    qty=pd.to_numeric(raw['quantity'],errors='coerce');price=pd.to_numeric(raw['unit_price'],errors='coerce')
    dates=pd.to_datetime(raw['invoice_date'],format='mixed',errors='coerce',dayfirst=True)
    finite_qty=qty.notna()&np.isfinite(qty);finite_price=price.notna()&np.isfinite(price)
    cancelled=invoice.str.startswith('C',na=False)
    valid_invoice=invoice.str.fullmatch(r'[0-9]+',na=False)
    valid_customer=customer.str.fullmatch(r'[0-9]+',na=False)&~customer.str.fullmatch(r'0+',na=False)
    missing_stock=stock.isna()|stock.eq('').fillna(False)
    duplicate_extra=raw.duplicated(subset=FIELDS,keep='first')
    format_review=~missing_stock&~stock.str.fullmatch(STANDARD_MERCHANDISE_PATTERN,na=False)
    flags={
        'exact_duplicate_extra':duplicate_extra,'missing_or_invalid_timestamp':dates.isna(),'cancelled_invoice':cancelled,
        'nonstandard_or_missing_invoice':~valid_invoice&~cancelled,'missing_or_invalid_customer_id':~valid_customer,
        'missing_stock_code':missing_stock,'stock_code_format_requires_review':format_review,
        'missing_or_nonfinite_quantity':~finite_qty,'nonpositive_quantity':finite_qty&(qty<=0),
        'missing_or_nonfinite_unit_price':~finite_price,'nonpositive_unit_price':finite_price&(price<=0),
        'missing_description':missing['description']}
    norm=pd.DataFrame({'source_row_id':raw['source_row_id'],'source_sheet':raw['source_sheet'].astype('string'),'source_excel_row':raw['source_excel_row'],
        'invoice_no':invoice,'stock_code':stock,'description':clean_text(raw['description']),'quantity':qty.astype('float64'),'invoice_date':dates,
        'unit_price':price.astype('float64'),'customer_id':customer,'country':clean_text(raw['country'])})
    return norm,flags,missing

def stock_code_policy(stock):
    """Conservative standard-code policy; ambiguous codes are quarantined, not called non-merchandise."""
    is_service=stock.isin(SERVICE_OR_ADMIN_CODES)|stock.str.startswith('GIFT_',na=False)
    standard=stock.str.fullmatch(STANDARD_MERCHANDISE_PATTERN,na=False)
    # Service rule has priority; unresolved nonstandard codes are a different class.
    return pd.Series(np.select([is_service.to_numpy(dtype=bool,na_value=False),standard.to_numpy(dtype=bool,na_value=False)],['service_or_admin_rule','standard_code'],'unresolved_nonstandard_code'),index=stock.index,dtype='string')

def assign_decisions(norm,flags):
    """Match Day 1 provisional funnel, then apply explicit code policy."""
    reason=pd.Series('retained',index=norm.index,dtype='string');rows=[]
    def apply(name,mask):
        eligible=reason.eq('retained');remove=eligible&mask.fillna(False)
        before=int(eligible.sum());n=int(remove.sum());reason.loc[remove]=name
        rows.append({'step':name,'rows_before':before,'removed_at_step':n,'rows_remaining':before-n})
    for name,mask in [
        ('exact_duplicate_extra',flags['exact_duplicate_extra']),
        ('invalid_timestamp',flags['missing_or_invalid_timestamp']),
        ('cancelled_invoice',flags['cancelled_invoice']),
        ('invalid_invoice',flags['nonstandard_or_missing_invoice']),
        ('invalid_customer',flags['missing_or_invalid_customer_id']),
        ('missing_stock_code',flags['missing_stock_code']),
        ('invalid_or_nonpositive_quantity',flags['missing_or_nonfinite_quantity']|flags['nonpositive_quantity']),
        ('invalid_or_nonpositive_unit_price',flags['missing_or_nonfinite_unit_price']|flags['nonpositive_unit_price'])
    ]:apply(name,mask)
    provisional=reason.eq('retained').copy();classification=stock_code_policy(norm['stock_code'])
    apply('service_or_admin_code',classification.eq('service_or_admin_rule'))
    apply('unresolved_nonstandard_code',classification.eq('unresolved_nonstandard_code'))
    return reason,provisional,classification,rows

def assign_partition(dates,train_end,validation_end):
    if dates.isna().any() or not train_end<validation_end:raise ValueError('Cannot partition invalid dates or cutoffs.')
    return pd.Series(np.select([(dates<train_end).to_numpy(dtype=bool),(dates<validation_end).to_numpy(dtype=bool)],['train','validation'],default='test'),index=dates.index,dtype='string')

def make_interactions(purchases):
    """One local binary positive event per customer/product within one time window."""
    if purchases.empty:raise ValueError('Interaction source is empty.')
    result=purchases.groupby(['customer_id','stock_code'],sort=True,dropna=False).agg(
        line_count=('source_row_id','size'),invoice_count=('invoice_no','nunique'),total_quantity=('quantity','sum'),
        first_purchase_at=('invoice_date','min'),last_purchase_at=('invoice_date','max')).reset_index()
    result['implicit_feedback']=np.ones(len(result),dtype=np.uint8)
    return result[INTERACTION_COLUMNS].sort_values(['customer_id','stock_code'],kind='stable').reset_index(drop=True)

def build_historical_catalog(purchases,cutoff):
    """Catalog includes every historically purchased item, even if it lacks description.
    Pick latest available nonblank description; exact timestamp ties use source_row_id.
    Caller must pass only events strictly before cutoff.
    """
    if purchases.empty or purchases['invoice_date'].isna().any() or not (purchases['invoice_date']<pd.Timestamp(cutoff)).all():
        raise ValueError('Historical catalog received events at/after cutoff or invalid dates.')
    catalog=purchases.groupby('stock_code',sort=True).agg(first_purchase_at=('invoice_date','min'),last_purchase_at=('invoice_date','max'),
        distinct_customers=('customer_id','nunique'),purchase_line_count=('source_row_id','size')).reset_index()
    desc=purchases.loc[purchases['description'].notna(),['stock_code','description','invoice_date','source_row_id']].sort_values(['invoice_date','source_row_id'],kind='stable').drop_duplicates('stock_code',keep='last')
    desc=desc.rename(columns={'invoice_date':'description_observed_at','source_row_id':'description_source_row_id'})
    catalog=catalog.merge(desc,on='stock_code',how='left',validate='one_to_one')
    catalog['description']=catalog['description'].astype('string')
    catalog['description_source_row_id']=catalog['description_source_row_id'].astype('Int64')
    return catalog[CATALOG_COLUMNS].sort_values('stock_code',kind='stable').reset_index(drop=True)
