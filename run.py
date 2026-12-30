"""Rebuild the CSV outputs, SQLite database and embedded Power BI inputs."""
from pathlib import Path
import base64, json, sqlite3, zlib
import pandas as pd

root=Path(__file__).resolve().parent
data=root/'data' if (root/'data/state_raw.csv').exists() else root
src=pd.read_csv(data/'state_raw.csv')
assert not src.duplicated(['State','Year']).any() and not src.isna().any().any()
control=src[src.State=='United States'].set_index('Year').drop(columns='State')
detail=src[src.State!='United States']
assert set(detail.Year)==set(range(2021,2026)) and detail.State.nunique()==51
assert detail.groupby('Year').size().eq(51).all() and (detail.iloc[:,2:]>0).all().all()
diff=detail.groupby('Year').sum(numeric_only=True)-control
assert diff.abs().max().max()<=5 and not diff.isna().any().any()
diff.to_csv(data/'rounding_delta_k.csv')
market=detail.melt(['Year','State'],var_name='Line',value_name='PremiumK')
market.to_csv(data/'market.csv',index=False)
tables={'Market':market,'Buildings':pd.read_csv(data/'buildings.csv'),'Underwriting':pd.read_csv(data/'underwriting.csv')}
assert tables['Buildings'].Activity.nunique()==14 and tables['Underwriting'].Coverage.nunique()==3
with sqlite3.connect(data/'commercial.sqlite') as db:
    views=['annual','states','occupancy','loss_trend']
    for v in views:
        db.execute('DROP VIEW IF EXISTS '+v)
    for name, df in tables.items():
        assert not df.isna().any().any()
        df.to_sql(name.lower(),db,if_exists='replace',index=False)
    db.execute('CREATE UNIQUE INDEX market_key ON market(Year,State,Line)')
    db.executescript((root/'sql/market.sql' if (root/'sql/market.sql').exists() else root/'market.sql').read_text())
    for v in views:
        result=pd.read_sql_query('SELECT * FROM '+v,db)
        result.to_csv(data/(v+'.csv'),index=False)
        print(result.head(5) if v!='annual' else result.tail(6))
        if v=='states':
            assert result.current_k.sum()==market.query('Year==2025').PremiumK.sum()
            print('Top five',result.share.head().sum())
        if v=='annual':
            assert result.groupby('Year').premium_k.sum().equals(market.groupby('Year').PremiumK.sum())
print(market.groupby('Year').PremiumK.sum())
print(tables['Buildings'].sum(numeric_only=True))
model=root/'powerbi/Commercial.SemanticModel/model.bim'
if model.exists():
    doc=json.loads(model.read_text())
    for t in doc['model']['tables']:
        raw=(data/(t['name'].lower()+'.csv')).read_bytes()
        payload=base64.b64encode(zlib.compress(raw)[2:-4]).decode()
        t['partitions'][0]['source']['expression'][1]='    Payload = "'+payload+'",'
    model.write_text(json.dumps(doc,indent=2),encoding='utf-8')

